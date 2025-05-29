from sqlalchemy import Column, Integer, String, Text, TIMESTAMP
from sqlalchemy.ext.mutable import MutableList
from app.database import Base
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import relationship

class Activities(Base):
    __tablename__ = "activities"
    activity_id = Column(Integer, primary_key=True)
    name = Column(String(255))
    description = Column(Text)
    no_of_activity = Column(Integer)
    duration = Column(Integer)
    no_of_people_per_activity = Column(Integer)
    dates = Column(MutableList.as_mutable(ARRAY(TIMESTAMP)))
    activity_score = Column(Integer)
    min_no_of_activities = Column(Integer)
    max_no_of_activities = Column(Integer)
    type = Column(String(10))  # "curs" or "lab"
    teaching_assistant = Column(Integer, nullable=True)

    users = relationship("UserActivities", back_populates="activity")
    activity_preferences = relationship("UserActivityPreferences", back_populates="activity")
    form_preferences = relationship("FormPreference", back_populates="activity")
