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


@app.get("/")
def root():
    return {
        "message": "AI Interview Simulator API is running."
    }