from sqlalchemy import Column, DateTime, Integer, ForeignKey
from app.database import Base
from sqlalchemy.orm import relationship

class UserActivities(Base):
    __tablename__ = "user_activities"
    user_activities_id = Column(Integer, primary_key=True)
    activity_id = Column(Integer, ForeignKey("activities.activity_id"))
    user_id = Column(Integer, ForeignKey("user.user_id"))
    assigned_date = Column(DateTime, nullable=True)

    activity = relationship("Activities", back_populates="users")
    user = relationship("User", back_populates="activities")
