import json

from sqlalchemy.orm import Session

from app.models.database import SessionLocal
from app.models.interveiw_session import InterviewSession


class SessionService:

    @staticmethod
    def create_session(
        role: str,
        interview_type: str,
        difficulty: str,
        questions: list
    ):

        db: Session = SessionLocal()

        try:
            session = InterviewSession(
                role=role,
                interview_type=interview_type,
                difficulty=difficulty,
                status="active",
                current_question_index=0,
                questions=json.dumps(questions),
                answers=json.dumps([])
            )

            db.add(session)
            db.commit()
            db.refresh(session)

            return session

        finally:
            db.close()

    @staticmethod
    def get_session(session_id: int):

        db: Session = SessionLocal()

        try:

            session = (
                db.query(InterviewSession)
                .filter(InterviewSession.id == session_id)
                .first()
            )

            return session

        finally:
            db.close()

    @staticmethod
    def get_current_question(session_id: int):

        db: Session = SessionLocal()

        try:

            session = (
                db.query(InterviewSession)
                .filter(InterviewSession.id == session_id)
                .first()
            )

            if session is None:
                return None

            questions = json.loads(session.questions)

            if session.current_question_index >= len(questions):
                return None

            return questions[session.current_question_index]

        finally:
            db.close()

    @staticmethod
    def save_answer(
        session_id: int,
        answer: str
    ):

        db: Session = SessionLocal()

        try:

            session = (
                db.query(InterviewSession)
                .filter(InterviewSession.id == session_id)
                .first()
            )

            if session is None:
                return None

            answers = json.loads(session.answers)

            answers.append(answer)

            session.answers = json.dumps(answers)

            session.current_question_index += 1

            db.commit()

            return session

        finally:
            db.close()

    @staticmethod
    def get_all_answers(session_id: int):

        db: Session = SessionLocal()

        try:

            session = (
                db.query(InterviewSession)
                .filter(InterviewSession.id == session_id)
                .first()
            )

            if session is None:
                return []

            return json.loads(session.answers)

        finally:
            db.close()

    @staticmethod
    def complete_session(session_id: int):

        db: Session = SessionLocal()

        try:

            session = (
                db.query(InterviewSession)
                .filter(InterviewSession.id == session_id)
                .first()
            )

            if session is None:
                return None

            session.status = "completed"

            db.commit()

            return session

        finally:
            db.close()