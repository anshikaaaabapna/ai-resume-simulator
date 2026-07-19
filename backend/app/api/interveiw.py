from fastapi import APIRouter

from app.services.questions_generator import generate_questions

router = APIRouter()


@router.post("/generate")
async def create_questions(request: dict):

    questions = generate_questions(
        candidate_profile=request["candidate_profile"],
        job_profile=request["job_profile"],
        skill_match=request["skill_match"],
        interview_type=request["interview_type"],
        difficulty=request["difficulty"],
        num_questions=request["num_questions"],
    )

    return {
        "questions": questions
    }