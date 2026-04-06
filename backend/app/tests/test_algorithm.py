def test_preference_score_example():
    from collections import defaultdict

    uid, aid = 1, 100
    user_activity_pref_map = defaultdict(list, {1: [100]})
    user_form_pref_map = defaultdict(set, {1: {"ai"}})
    activity_data = {
        100: {"form_text": {"ai"}},
    }
    conflict_stats = defaultdict(int)

    def preference_score(uid, aid):
        score = 0
        if aid in user_activity_pref_map[uid]:
            score += 2
        if user_form_pref_map[uid] & activity_data[aid]["form_text"]:
            score += 1
        score -= conflict_stats[(uid, aid)]
        return score

    assert preference_score(uid, aid) == 3
