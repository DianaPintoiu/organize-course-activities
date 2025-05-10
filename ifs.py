from collections import defaultdict

def assign_students_to_activities(students, activities):
    """
    Assign students to activities based on preferences, form match, and preferred peers.

    Args:
        students (list of dict): Each student must have keys 'id', 'name', 'preferences', 'form_pref', 'preference_person'.
        activities (list of dict): Each activity must have keys 'code', 'name', 'score', 'max_students', 'development_focus'.

    Returns:
        dict: Mapping of student names to their assigned activities.
    """
    student_lookup = {s["name"]: s for s in students}

    # Reset activity assignments
    for activity in activities:
        activity["assigned_students"] = []

    activity_map = {a["code"]: a for a in activities}
    student_assignments = defaultdict(list)
    assigned_students = set()

    for student in students:
        if student["name"] in assigned_students:
            continue

        total_score = 0
        assignments = []

        friend_name = student.get("preference_person")
        friend = student_lookup.get(friend_name) if friend_name else None
        friend_total_score = 0
        friend_assignments = []

        for strict in [True, False]:  # strict match then relaxed match
            for pref in student["preferences"]:
                if pref not in activity_map:
                    continue
                activity = activity_map[pref]

                required_slots = 2 if friend else 1
                if len(activity["assigned_students"])+required_slots > activity["max_students"]:
                    continue

                form_match_student = student["form_pref"].lower() in activity["development_focus"].lower()
                form_match_friend = friend and friend["form_pref"].lower() in activity["development_focus"].lower()

                if not strict:
                    form_match_student = True
                    form_match_friend = True

                # If the activity is worth 5 points, assign it alone
                if activity["score"] == 5:
                    if not friend and form_match_student:
                        activity["assigned_students"].append(student["id"])
                        assignments.append(activity["name"])
                        total_score = 5
                        break
                    elif friend and form_match_student and form_match_friend:
                        activity["assigned_students"].extend([student["id"], friend["id"]])
                        assignments.append(activity["name"])
                        friend_assignments.append(activity["name"])
                        total_score = 5
                        friend_total_score = 5
                        assigned_students.add(friend["name"])
                        break

                # Joint assignment with 4-point limit across multiple activities
                elif (
                    friend
                    and form_match_student
                    and form_match_friend
                    and total_score + activity["score"] <= 4
                    and friend_total_score + activity["score"] <= 4
                    ):
                    activity["assigned_students"].extend([student["id"], friend["id"]])
                    assignments.append(activity["name"])
                    friend_assignments.append(activity["name"])
                    total_score += activity["score"]
                    friend_total_score += activity["score"]
                    assigned_students.add(friend["name"])

                # Solo assignment with 4-point limit across multiple activities
                elif not friend and form_match_student and total_score + activity["score"] <= 4:
                    activity["assigned_students"].append(student["id"])
                    assignments.append(activity["name"])
                    total_score += activity["score"]

                # Stop assigning more if the score cap is reached
                if total_score >= 4 and (not friend or friend_total_score >= 4):
                    break
            if total_score >= 4 and (not friend or friend_total_score >= 4):
                break

        if assignments:
            student_assignments[student["name"]] = assignments
        if friend and friend_assignments:
            student_assignments[friend["name"]] = friend_assignments

    return dict(student_assignments)
