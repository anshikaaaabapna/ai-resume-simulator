from pydantic import BaseModel


class JobProfile(BaseModel):
    job_title: str
    required_skills: list[str]
    preferred_skills: list[str]
    responsibilities: list[str]
    experience: str
    education: str
    keywords: list[str]
    
class InterviewQuestion(BaseModel):
    question: str
    category: str
    difficulty: str
    topic: str
