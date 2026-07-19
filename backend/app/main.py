from fastapi import FastAPI

from app.api.resume import router as resume_router

app = FastAPI(
    title="AI Interview Simulator"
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

@app.get("/")
def root():
    return {
        "message": "AI Interview Simulator API is running."
    }