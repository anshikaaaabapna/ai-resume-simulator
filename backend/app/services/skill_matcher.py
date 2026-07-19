def match_skills(candidate_skills, required_skills):

    candidate = {skill.lower() for skill in candidate_skills}
    required = {skill.lower() for skill in required_skills}

    matched = sorted(candidate.intersection(required))
    missing = sorted(required.difference(candidate))

    score = 0

    if required:
        score = round((len(matched) / len(required)) * 100, 2)

    return {
        "match_score": score,
        "matched_skills": matched,
        "missing_skills": missing
    }