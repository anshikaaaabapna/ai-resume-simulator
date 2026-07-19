from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text

from app.models.database import Base


class InterviewSession(Base):

    __tablename__ = "interview_sessions"

    id = Column(Integer, primary_key=True, index=True)

    role = Column(String)

    interview_type = Column(String)

    difficulty = Column(String)

    status = Column(String, default="active")

    current_question_index = Column(Integer, default=0)

    questions = Column(Text)

    answers = Column(Text)