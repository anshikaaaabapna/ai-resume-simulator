import json

from app.prompts.followup import RESUME_ANALYSIS_PROMPT
from app.services.llm_services import ask_llm


def analyze_resume(resume_text: str):
    prompt = RESUME_ANALYSIS_PROMPT.format(resume=resume_text)

    response = ask_llm(prompt)

    response = (
        response.replace("```json", "")
        .replace("```", "")
        .strip()
    )

    return json.loads(response)