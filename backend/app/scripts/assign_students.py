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


def run_ifs_assignment(db: Session):
    students = db.query(User).filter(User.role == "student").all()
    student_ids = [s.user_id for s in students]
    student_lookup = {s.user_id: s for s in students}

    user_activity_pref_map = defaultdict(list)
    for pref in db.query(UserActivityPreferences).all():
        user_activity_pref_map[pref.user_id].append(pref.activity_id)

    form_pref_map = db.query(UserFormPreference).join(FormPreference).all()
    user_form_pref_map = defaultdict(set)
    for fp in form_pref_map:
        user_form_pref_map[fp.user_id].add(fp.form_preference.text.lower())
    
    # print("User Form Preference Map")
    # print(user_form_pref_map)

    activity_form_pref_map = defaultdict(set)
    for f in db.query(FormPreference).all():
        activity_form_pref_map[f.activity_id].add(f.text.lower())
    
    # print("Activity Form Preference Map")
    # print(activity_form_pref_map)

    # Load all activity data including datetime list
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
    user_schedule = defaultdict(set)
    current_assignments = defaultdict(list)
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
            if sum(activity_data[aid]["score"] for aid in current_assignments[uid]) < 4:
                return uid
        return None

    def can_assign(uid, aid, dt):
        student = student_lookup[uid]
        if activity_data[aid]["type"] == "lab":
            if student.teaching_assistant != activity_data[aid]["teaching_assistant"]:
                return False
        return (
            activity_data[aid]["score"] <= 4 - sum(activity_data[x]["score"] for x in current_assignments[uid])
            and dt not in user_schedule[uid]
            and aid not in current_assignments[uid]
        )

    def select_session(uid):
        scored_options = []
        preferred = set(user_activity_pref_map.get(uid, []))
        form_based = set()
        for aid, data in activity_data.items():
            if user_form_pref_map[uid] & data["form_text"]:
                form_based.add(aid)
        candidate_ids = list(preferred) + list(form_based - preferred)

        for aid in candidate_ids:
            for dt in activity_data[aid]["dates"]:
                if can_assign(uid, aid, dt):
                    score = preference_score(uid, aid)
                    scored_options.append((aid, dt, score))

        # Fallback: try any assignable activity
        if not scored_options:
            for aid, data in activity_data.items():
                if aid in preferred or aid in form_based:
                    continue  # already tried
                for dt in data["dates"]:
                    if can_assign(uid, aid, dt):
                        scored_options.append((aid, dt, 0))  # fallback, no score

        scored_options.sort(key=lambda x: -x[2])
        return (scored_options[0][0], scored_options[0][1]) if scored_options else (None, None)


    for _ in range(2000):
        uid = select_variable()
        if uid is None:
            break

        aid, dt = select_session(uid)
        if not aid or not dt:
            for aid_fallback, data in activity_data.items():
                if aid_fallback in current_assignments[uid]:
                    continue
                for dt_fallback in data["dates"]:
                    total = sum(activity_data[x]["score"] for x in current_assignments[uid])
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

        friend_emails = student_lookup[uid].preference_person or []
        friend_ids = []
        for email in friend_emails:
            for sid in student_ids:
                if student_lookup[sid].email == email:
                    friend_ids.append(sid)
                    break

        assigned_group = []
        if (
            activity_data[aid]["multi_user_allowed"]
            and len(session_assignments[(aid, dt)]) + 1 <= activity_data[aid]["capacity"]
        ):
            for fid in friend_ids:
                if fid != uid and can_assign(fid, aid, dt):
                    assigned_group.append(fid)
                    if len(session_assignments[(aid, dt)]) + len(assigned_group) + 1 > activity_data[aid]["capacity"]:
                        assigned_group.pop()
                        break

        for fid in assigned_group:
            current_assignments[fid].append(aid)
            session_assignments[(aid, dt)].add(fid)
            user_schedule[fid].add(dt)

        current_assignments[uid].append(aid)
        session_assignments[(aid, dt)].add(uid)
        user_schedule[uid].add(dt)

        total = sum(activity_data[x]["score"] for x in current_assignments[uid])
        if total > 4:
            removed = current_assignments[uid].pop(0)
            for k in session_assignments:
                if uid in session_assignments[k] and k[0] == removed:
                    session_assignments[k].remove(uid)
                    user_schedule[uid].discard(k[1])
                    break
            conflict_stats[(uid, removed)] += 1
            explanations[uid][aid].append(("exceeds 4 points", removed))

        for sid in current_assignments:
            if (
                sid not in best_assignments
                or sum(activity_data[aid]["score"] for aid in current_assignments[sid])
                > sum(activity_data[aid]["score"] for aid in best_assignments.get(sid, []))
            ):
                best_assignments[sid] = current_assignments[sid][:]

    print("Assigned students")
    print(best_assignments)
    unassigned = [uid for uid in student_ids if not best_assignments.get(uid)]
    print(f"\n⚠️ Final unassigned students: {unassigned}")

    print("\n👥 Students assigned with their preference person (same session):")
    reverse_schedule = defaultdict(list)
    for (aid, dt), user_ids in session_assignments.items():
        for uid in user_ids:
            reverse_schedule[uid].append((aid, dt))

    for uid in student_ids:
        student = student_lookup[uid]
        friend_emails = student.preference_person or []
        friend_ids = []
        for email in friend_emails:
            for other_id, other_student in student_lookup.items():
                if other_student.email == email:
                    friend_ids.append(other_id)
                    break

        user_sessions = set(reverse_schedule.get(uid, []))
        shared_sessions = []
        for fid in friend_ids:
            if fid in reverse_schedule:
                fid_sessions = set(reverse_schedule.get(fid, []))
                shared = user_sessions & fid_sessions
                shared_sessions.extend([(fid, aid, dt) for (aid, dt) in shared if activity_data[aid]["multi_user_allowed"]])

        if shared_sessions:
            for fid, aid, dt in shared_sessions:
                print(f"✅ {student.firstname} (ID {uid}) and {student_lookup[fid].firstname} (ID {fid}) share activity {aid} at {dt}")
        else:
            if friend_ids:
                for fid in friend_ids:
                    print(f"❌ {student.firstname} (ID {uid}) and {student_lookup[fid].firstname} (ID {fid}) were not assigned together in any shared session.")

    return {"assigned_users": len(best_assignments), "total_activities": sum(len(a) for a in best_assignments.values())}
