import json

from app.prompts.interview_prompt import INTERVIEW_PROMPT
from app.services.llm_services import ask_llm


def generate_questions(
    candidate_profile,
    job_profile,
    skill_match,
    interview_type,
    difficulty,
    num_questions,
):

    prompt = INTERVIEW_PROMPT.format(
        candidate_profile=candidate_profile,
        job_profile=job_profile,
        skill_match=skill_match,
        interview_type=interview_type,
        difficulty=difficulty,
        num_questions=num_questions,
    )

    response = ask_llm(prompt)

    response = (
        response.replace("```json", "")
        .replace("```", "")
        .strip()
    )

    return json.loads(response)