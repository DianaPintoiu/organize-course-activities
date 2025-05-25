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

    # print("User Activity Preference Map")
    # print(user_activity_pref_map)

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
            "dates": a.dates or [],  # list of datetime
            "capacity": a.no_of_people_per_activity,
        }

    # Session and user tracking
    session_assignments = defaultdict(set)  # (activity_id, datetime) -> user_ids
    user_schedule = defaultdict(set)        # user_id -> datetime slots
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

        # Try preferred + form matches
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
        if uid in [42, 44]:
            print(f"\n🔍 Evaluating student {uid}...")
            print(f"  - Current total score: {sum(activity_data[aid]['score'] for aid in current_assignments[uid])}")
            print(f"  - Already assigned: {current_assignments[uid]}")
            print(f"  - Schedule: {user_schedule[uid]}")

        if uid is None:
            break

        aid, dt = select_session(uid)
        if not aid or not dt:
            # Absolute fallback: try anything that doesn't conflict
            for aid_fallback, data in activity_data.items():
                if aid_fallback in current_assignments[uid]:
                    continue
                for dt_fallback in data["dates"]:
                    total = sum(activity_data[x]["score"] for x in current_assignments[uid])
                    if dt_fallback in user_schedule[uid]:
                        continue
                    if (total == 0 and data["score"] <= 5) or (total + data["score"] <= 4):
                        aid = aid_fallback
                        dt = dt_fallback
                        break
                if aid and dt:
                    break

            if not aid or not dt:
                print(f"❌ Student {uid} could not be assigned at all.")
                continue  # Skip only if nothing works
        if uid in [42, 44]:
            print(f"  - Fallback chose activity {aid} at {dt} ✔" if aid and dt else "  ❌ Fallback failed to assign anything.")



        # Preference person logic
        friend_email = student_lookup[uid].preference_person
        friend_id = None
        if friend_email:
            for sid in student_ids:
                if student_lookup[sid].email == friend_email:
                    friend_id = sid
                    break

        friend_assigned = False
        if (
            friend_id
            and friend_id != uid
            and aid in user_activity_pref_map.get(friend_id, [])
            and can_assign(friend_id, aid, dt)
            and activity_data[aid]["multi_user_allowed"]
            and len(session_assignments[(aid, dt)]) < activity_data[aid]["capacity"] - 1
        ):
            current_assignments[friend_id].append(aid)
            session_assignments[(aid, dt)].add(friend_id)
            user_schedule[friend_id].add(dt)
            friend_assigned = True

        current_assignments[uid].append(aid)
        session_assignments[(aid, dt)].add(uid)
        user_schedule[uid].add(dt)

        # Remove if over 4 points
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

        if friend_assigned:
            friend_total = sum(activity_data[x]["score"] for x in current_assignments[friend_id])
            if friend_total > 4:
                current_assignments[friend_id].pop()
                session_assignments[(aid, dt)].remove(friend_id)
                user_schedule[friend_id].discard(dt)
                conflict_stats[(friend_id, aid)] += 1
                explanations[friend_id][aid].append(("exceeds 4 points", aid))

        for sid in current_assignments:
            if (
                sid not in best_assignments
                or sum(activity_data[aid]["score"] for aid in current_assignments[sid])
                > sum(activity_data[aid]["score"] for aid in best_assignments.get(sid, []))
            ):
                best_assignments[sid] = current_assignments[sid][:]


    # create rows in the db with the assignments
    # for uid, aids in best_assignments.items():
    #     for aid in aids:
    #         ua = UserActivityCreate(user_id=uid, activity_id=aid)
    #         create_user_activity(db, ua)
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
        friend_email = student.preference_person

        if not friend_email:
            continue

        # Resolve friend by email
        friend_id = None
        for other_id, other_student in student_lookup.items():
            if other_student.email == friend_email:
                friend_id = other_id
                break

        if not friend_id:
            continue

        user_sessions = set(reverse_schedule.get(uid, []))
        friend_sessions = set(reverse_schedule.get(friend_id, []))
        shared_sessions = user_sessions & friend_sessions

        valid_sessions = [
            (aid, dt)
            for (aid, dt) in shared_sessions
            if activity_data[aid]["multi_user_allowed"]
        ]

        if valid_sessions:
            shared_ids = list({aid for aid, dt in valid_sessions})
            print(f"✅ {student.firstname} (ID {uid}) and {student_lookup[friend_id].firstname} (ID {friend_id}) share sessions in activities: {shared_ids}")
        else:
            print(f"❌ {student.firstname} (ID {uid}) and {student_lookup[friend_id].firstname} (ID {friend_id}) were not assigned together in any shared session.")


    return {"assigned_users": len(best_assignments), "total_activities": sum(len(a) for a in best_assignments.values())}
