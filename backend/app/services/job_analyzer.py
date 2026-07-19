import json

from app.prompts.job_prompt import JOB_ANALYSIS_PROMPT
from app.services.llm_services import ask_llm


def analyze_job_description(job_description: str):

    prompt = JOB_ANALYSIS_PROMPT.format(
        job_description=job_description
    )

    response = ask_llm(prompt)

    response = (
        response
        .replace("```json", "")
        .replace("```", "")
        .strip()
    )

    return json.loads(response)