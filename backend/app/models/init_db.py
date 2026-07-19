from app.models.database import engine

from app.models.interveiw_session import InterviewSession

InterviewSession.metadata.create_all(bind=engine)

print("Database Created")