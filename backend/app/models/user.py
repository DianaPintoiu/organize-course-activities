from sqlalchemy import ARRAY, Column, Integer, String
from app.database import Base
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__ = "user"
    user_id = Column(Integer, primary_key=True, index=True)
    email = Column(String(50), nullable=False, unique=True)
    firstname = Column(String(50), nullable=False)
    lastname = Column(String(50), nullable=False)
    role = Column(String(50), nullable=False)
    password_hash = Column(String(200), nullable=False)
    preference_person = Column(ARRAY(String))
    teaching_assistant = Column(Integer, nullable=True)

    activity_preferences = relationship("UserActivityPreferences", back_populates="user")
    activities = relationship("UserActivities", back_populates="user")
    form_preferences = relationship("UserFormPreference", back_populates="user")


