from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.session_service import SessionService

router = APIRouter()


class CreateSessionRequest(BaseModel):
    role: str
    interview_type: str
    difficulty: str
    questions: list


class AnswerRequest(BaseModel):
    answer: str


@router.post("/create")
async def create_session(request: CreateSessionRequest):

    session = SessionService.create_session(
        role=request.role,
        interview_type=request.interview_type,
        difficulty=request.difficulty,
        questions=request.questions
    )

    return {
        "message": "Interview session created successfully",
        "session_id": session.id,
        "status": session.status
    }


@router.get("/{session_id}")
async def get_session(session_id: int):

    session = SessionService.get_session(session_id)

    if session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found."
        )

    return {
        "session_id": session.id,
        "role": session.role,
        "interview_type": session.interview_type,
        "difficulty": session.difficulty,
        "status": session.status,
        "current_question_index": session.current_question_index
    }


@router.get("/{session_id}/question")
async def get_current_question(session_id: int):

    question = SessionService.get_current_question(session_id)

    if question is None:
        raise HTTPException(
            status_code=404,
            detail="No more questions available."
        )

    return {
        "question": question
    }


@router.post("/{session_id}/answer")
async def submit_answer(
    session_id: int,
    request: AnswerRequest
):

    session = SessionService.save_answer(
        session_id=session_id,
        answer=request.answer
    )

    if session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found."
        )

    return {
        "message": "Answer saved successfully.",
        "next_question_index": session.current_question_index
    }


@router.get("/{session_id}/answers")
async def get_answers(session_id: int):

    answers = SessionService.get_all_answers(session_id)

    return {
        "answers": answers
    }


@router.post("/{session_id}/complete")
async def complete_session(session_id: int):

    session = SessionService.complete_session(session_id)

    if session is None:
        raise HTTPException(
            status_code=404,
            detail="Session not found."
        )

    return {
        "message": "Interview completed successfully.",
        "status": session.status
    }