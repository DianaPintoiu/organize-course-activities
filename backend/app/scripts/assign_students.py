from sqlalchemy.orm import Session
from app.models.user import User
from app.models.user_activity_preferences import UserActivityPreferences
from app.models.user_form_preferences import UserFormPreference
from app.models.form_preferences import FormPreference
from app.models.activity import Activities
from app.crud.user_activities import create_user_activity
from app.schemas.user_activities import UserActivityCreate
from collections import defaultdict
from datetime import datetime
from app.models.user_activities import UserActivities
from app.scripts.send_reminder_scheduler import start_reminder_scheduler
from app.scripts.export_to_excel import export_assignments_to_excel


_selected_student_ids = None

def filter_students_by_ids(ids):
    global _selected_student_ids
    if ids is not None:
        _selected_student_ids = set(ids)
    else:
        _selected_student_ids = None

def run_ifs_assignment(db: Session, benchmarking_mode=False):
    # Delete all existing user activities
    db.query(UserActivities).delete()
    db.commit()
    students = db.query(User).filter(User.role == "student")
    # Filter students by selected IDs if provided (Used for benchmarking)
    if _selected_student_ids is not None:
        students = students.filter(User.user_id.in_(_selected_student_ids))
    students = students.all()
    student_ids = [s.user_id for s in students]
    student_lookup = {s.user_id: s for s in students}

    user_activity_pref_map = defaultdict(list)
    for pref in db.query(UserActivityPreferences).all():
        user_activity_pref_map[pref.user_id].append(pref.activity_id)

    form_pref_map = db.query(UserFormPreference).join(FormPreference).all()
    user_form_pref_map = defaultdict(set)
    for fp in form_pref_map:
        user_form_pref_map[fp.user_id].add(fp.form_preference.text.lower())

    activity_form_pref_map = defaultdict(set)
    for f in db.query(FormPreference).all():
        activity_form_pref_map[f.activity_id].add(f.text.lower())

    activity_data = {}
    for a in db.query(Activities).all():
        activity_data[a.activity_id] = {
            "score": a.activity_score,
            "multi_user_allowed": a.no_of_people_per_activity > 1,
            "form_text": activity_form_pref_map.get(a.activity_id, set()),
            "dates": a.dates or [],
            "capacity": a.no_of_people_per_activity,
            "type": a.type,
            "teaching_assistant": a.teaching_assistant,
        }

    session_assignments = defaultdict(set)
    activity_session_usage = defaultdict(set)
    user_schedule = defaultdict(set)
    current_assignments = defaultdict(list)  # (aid, dt) tuples
    best_assignments = {}
    conflict_stats = defaultdict(int)
    explanations = defaultdict(lambda: defaultdict(list))

    def preference_score(uid, aid):
        score = 0
        if aid in user_activity_pref_map.get(uid, []):
            score += 2
        if user_form_pref_map[uid] & activity_data[aid]["form_text"]:
            score += 1
        score -= conflict_stats[(uid, aid)]
        return score

    def select_variable():
        for uid in student_ids:
            total_score = sum(activity_data[aid]["score"] for aid, _ in current_assignments[uid])
            if total_score < 4:
                return uid
        return None

    def can_assign(uid, aid, dt):
        student = student_lookup[uid]
        if activity_data[aid]["type"] == "lab" and student.teaching_assistant != activity_data[aid]["teaching_assistant"]:
            return False

        already = sum(activity_data[a]["score"] for a, _ in current_assignments[uid])
        fits_score = (
            activity_data[aid]["score"] == 5 and already == 0
            or activity_data[aid]["score"] <= 4 - already
        )
        fits_capacity = len(session_assignments[(aid, dt)]) < activity_data[aid]["capacity"]

        return (
            fits_score
            and dt not in user_schedule[uid]
            and aid not in [a for a, _ in current_assignments[uid]]
            and fits_capacity
        )

    def select_session(uid):
        scored_options = []
        preferred = set(user_activity_pref_map.get(uid, []))
        form_based = {aid for aid, data in activity_data.items() if user_form_pref_map[uid] & data["form_text"]}
        candidate_ids = list(preferred) + list(form_based - preferred)

        for aid in candidate_ids:
            for dt in activity_data[aid]["dates"]:
                if can_assign(uid, aid, dt):
                    score = preference_score(uid, aid)
                    scored_options.append((aid, dt, score))

        if not scored_options:
            for aid, data in activity_data.items():
                if aid in preferred or aid in form_based:
                    continue
                for dt in data["dates"]:
                    if can_assign(uid, aid, dt):
                        scored_options.append((aid, dt, 0))

        scored_options.sort(key=lambda x: -x[2])
        return (scored_options[0][0], scored_options[0][1]) if scored_options else (None, None)

    for _ in range(5000):
        uid = select_variable()
        if uid is None:
            break

        aid, dt = select_session(uid)
        if not aid or not dt:
            for aid_fallback, data in activity_data.items():
                if aid_fallback in [a for a, _ in current_assignments[uid]]:
                    continue
                for dt_fallback in data["dates"]:
                    total = sum(activity_data[a]["score"] for a, _ in current_assignments[uid])
                    if dt_fallback in user_schedule[uid]:
                        continue
                    if (total == 0 and data["score"] <= 5) or (total + data["score"] <= 4):
                        if can_assign(uid, aid_fallback, dt_fallback):
                            aid = aid_fallback
                            dt = dt_fallback
                            break
                if aid and dt:
                    break
            if not aid or not dt:
                continue

        friend_ids = []
        for val in (student_lookup[uid].preference_person or []):
            try:
                fid = int(val)
                if fid != uid and fid in student_lookup:
                    friend_ids.append(fid)
            except (ValueError, TypeError):
                continue

        assigned_group = []
        if activity_data[aid]["multi_user_allowed"]:
            for fid in friend_ids:
                if fid != uid and can_assign(fid, aid, dt):
                    assigned_group.append(fid)
                    if len(session_assignments[(aid, dt)]) + len(assigned_group) + 1 > activity_data[aid]["capacity"]:
                        assigned_group.pop()
                        break

        for fid in assigned_group:
            current_assignments[fid].append((aid, dt))
            session_assignments[(aid, dt)].add(fid)
            user_schedule[fid].add(dt)
            activity_session_usage[aid].add(dt)

        current_assignments[uid].append((aid, dt))
        session_assignments[(aid, dt)].add(uid)
        user_schedule[uid].add(dt)
        activity_session_usage[aid].add(dt)

        total = sum(activity_data[a]["score"] for a, _ in current_assignments[uid])
        has_5_point = any(activity_data[a]["score"] == 5 and len(current_assignments[uid]) == 1 for a, _ in current_assignments[uid])

        if total > 4 and not has_5_point:
            removed = current_assignments[uid].pop(0)
            removed_aid, removed_dt = removed
            for k in session_assignments:
                if uid in session_assignments[k] and k == (removed_aid, removed_dt):
                    session_assignments[k].remove(uid)
                    user_schedule[uid].discard(removed_dt)
                    activity_session_usage[removed_aid].discard(removed_dt)
                    break
            conflict_stats[(uid, removed_aid)] += 1
            explanations[uid][aid].append(("exceeds 4 points", removed_aid))

        for sid in current_assignments:
            if (
                sid not in best_assignments
                or sum(activity_data[a]["score"] for a, _ in current_assignments[sid])
                > sum(activity_data[a]["score"] for a, _ in best_assignments.get(sid, []))
            ):
                best_assignments[sid] = current_assignments[sid][:]

    print("✅ Assigned students")
    print(best_assignments)
    unassigned = [uid for uid in student_ids if not best_assignments.get(uid)]
    print(f"\n⚠️ Final unassigned students: {unassigned}")

    activity_usage_summary = defaultdict(int)
    for (aid, dt), assigned_users in session_assignments.items():
        activity_usage_summary[aid] += len(assigned_users)

    # print("\n✅ Corrected Activity Assignment Summary:")
    # for aid, count in activity_usage_summary.items():
    #     print(f"Activity {aid} has {count} total students assigned across all sessions")

    count = 0
    for uid, assignments in best_assignments.items():
        for aid, dt in assignments:
            create_user_activity(db, UserActivityCreate(user_id=uid, activity_id=aid, assigned_date=dt))
            count += 1
    if count > 0 and not benchmarking_mode:
        start_reminder_scheduler()
        print("Expoting assignments to Excel...")
        export_assignments_to_excel(db)
    return {
        "assigned_users": len(best_assignments),
        "total_activities": count,
        "unassigned": unassigned,
        "students_assigned_in_database": count,
    }
