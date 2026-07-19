from fastapi import APIRouter

from app.services.job_analyzer import analyze_job_description

router = APIRouter()


@router.post("/analyze")
async def analyze_job(job_description: str):

    profile = analyze_job_description(job_description)

    return profile