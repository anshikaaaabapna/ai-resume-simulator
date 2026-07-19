from fastapi import FastAPI

from app.api.resume import router as resume_router
from app.api.interveiw import router as interview_router

app = FastAPI(
    title="AI Interview Simulator"
)

app.include_router(
    interview_router,
    prefix="/interview",
    tags=["Interview"]
)

app.include_router(
    resume_router,
    prefix="/resume",
    tags=["Resume"]
)

from app.api.job import router as job_router

app.include_router(
    job_router,
    prefix="/job",
    tags=["Job"]
)

from app.api.session import router as session_router

app.include_router(
    session_router,
    prefix="/session",
    tags=["Session"]
)

@app.get("/")
def root():
    return {
        "message": "AI Interview Simulator API is running."
    }