from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.database import Base

class FormPreference(Base):
    __tablename__ = "form_preferences"

    form_preferences_id = Column(Integer, primary_key=True)
    activity_id = Column(Integer, ForeignKey("activities.activity_id"), nullable=False)
    text = Column(Text, nullable=False)

    activity = relationship("Activities", back_populates="form_preferences")
    selected_by_users = relationship("UserFormPreference", back_populates="form_preference")