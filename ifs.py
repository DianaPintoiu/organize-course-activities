import pandas as pd
import random

# Load Data
users = pd.read_csv("user.csv")
activities = pd.read_csv("activities.csv")
user_activity_preferences = pd.read_csv("user_activity_preferences.csv")
user_form_preferences = pd.read_csv("user_form_preferences.csv")
form_preferences = pd.read_csv("form_preferences.csv")

# Build Mappings
user_activity_pref_map = user_activity_preferences.groupby("user_id")["activity_id"].apply(list).to_dict()
form_pref_map = user_form_preferences.merge(form_preferences, on="form_preferences_id")
user_form_pref_map = form_pref_map.groupby("user_id")["text"].apply(lambda x: set(x.str.lower())).to_dict()
activity_form_pref_map = form_preferences.groupby("activity_id")["text"].apply(lambda x: set(x.str.lower())).to_dict()
activity_data = activities.set_index("activity_id").to_dict("index")
students = users[users["role"] == "student"].copy()

# Trackers
assignments = {}
activity_slots_used = {aid: 0 for aid in activities["activity_id"]}
conflict_stats = {}
explanations = {}

# Variable Selection
def select_variable(current_assignments):
    for student_id in students["user_id"]:
        if student_id not in current_assignments or sum(activity_data[aid]["activity_score"] for aid in current_assignments[student_id]) < 4:
            return student_id
    return None

# Preference Score
def preference_score(student_id, activity_id):
    score = 0
    if student_id in user_activity_pref_map and activity_id in user_activity_pref_map[student_id]:
        score += 2
    if student_id in user_form_pref_map and activity_id in activity_form_pref_map:
        if user_form_pref_map[student_id] & activity_form_pref_map[activity_id]:
            score += 1
    return score - conflict_stats.get((student_id, activity_id), 0)

# Value Selection
def select_value(student_id, current_assignments):
    domain = user_activity_pref_map.get(student_id, [])
    remaining = 4 - sum(activity_data[aid]["activity_score"] for aid in current_assignments.get(student_id, []))
    candidates = [(aid, preference_score(student_id, aid)) for aid in domain if activity_slots_used[aid] < activity_data[aid]["no_of_people_per_activity"] and activity_data[aid]["activity_score"] <= remaining]
    candidates.sort(key=lambda x: -x[1])
    return candidates[0][0] if candidates else None

# Main Loop
iteration = 0
max_iterations = 2000
current_assignments = {}
best_assignments = {}

while iteration < max_iterations:
    student_id = select_variable(current_assignments)
    if student_id is None:
        break
    activity_id = select_value(student_id, current_assignments)
    if activity_id is None:
        iteration += 1
        continue
    if activity_slots_used[activity_id] >= activity_data[activity_id]["no_of_people_per_activity"]:
        conflict_stats[(student_id, activity_id)] = conflict_stats.get((student_id, activity_id), 0) + 1
        iteration += 1
        continue
    current_assignments.setdefault(student_id, []).append(activity_id)
    activity_slots_used[activity_id] += 1
    total_score = sum(activity_data[aid]["activity_score"] for aid in current_assignments[student_id])
    if total_score > 4:
        removed = current_assignments[student_id].pop(0)
        activity_slots_used[removed] -= 1
        conflict_stats[(student_id, removed)] = conflict_stats.get((student_id, removed), 0) + 1
        explanations.setdefault(student_id, {}).setdefault(activity_id, []).append(("exceeds 4 points", removed))
    if len(current_assignments) > len(best_assignments):
        best_assignments = {k: v[:] for k, v in current_assignments.items()}
    iteration += 1

# Output
final_df = pd.DataFrame([(sid, ', '.join(str(aid) for aid in aids)) for sid, aids in best_assignments.items()], columns=["student_id", "assigned_activity_ids"])
final_df.to_csv("final_assignments.csv", index=False)
