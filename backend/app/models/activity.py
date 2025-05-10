from sqlalchemy import Column, Integer, String, Text
from app.database import Base
from sqlalchemy.orm import relationship

class Activities(Base):
    __tablename__ = "activities"
    activity_id = Column(Integer, primary_key=True)
    name = Column(String(255))
    description = Column(Text)
    no_of_activity = Column(Integer)
    duration = Column(Integer)
    no_of_people_per_activity = Column(Integer)
    dates = Column(Text)
    activity_score = Column(Integer)
    min_no_of_activities = Column(Integer)
    max_no_of_activities = Column(Integer)

    users = relationship("UserActivities", back_populates="activity")
    activity_preferences = relationship("UserActivityPreferences", back_populates="activity")
    form_preferences = relationship("FormPreference", back_populates="activity")
