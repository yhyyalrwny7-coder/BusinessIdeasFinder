from logic.ideas_db import IDEAS

def filter_ideas(budget, project_type, time, selected_skills):
    scored_ideas = []

    for idea in IDEAS:
        score = 0

        if idea["budget"] == budget:
            score += 3

        if idea["type"] == project_type:
            score += 3

        if idea["time"] == time:
            score += 2

        for skill in selected_skills:
            if skill in idea["skills"]:
                score += 2

        scored_ideas.append((score, idea))

    scored_ideas.sort(key=lambda x: x[0], reverse=True)

    return [idea for score, idea in scored_ideas[:3]]