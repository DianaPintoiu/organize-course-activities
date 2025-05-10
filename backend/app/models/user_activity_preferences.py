from sqlalchemy import Column, Integer, ForeignKey, String
from app.database import Base
from sqlalchemy.orm import relationship

class UserActivityPreferences(Base):
    __tablename__ = "user_activity_preferences"
    user_preferences_id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("user.user_id"))
    activity_id = Column(Integer, ForeignKey("activities.activity_id"))

    user = relationship("User", back_populates="activity_preferences")
    activity = relationship("Activities", back_populates="activity_preferences")
