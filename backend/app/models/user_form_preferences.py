from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.database import Base


class UserFormPreference(Base):
    __tablename__ = "user_form_preferences"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("user.user_id"), nullable=False)
    form_preferences_id = Column(Integer, ForeignKey("form_preferences.form_preferences_id"), nullable=False)

    user = relationship("User", back_populates="form_preferences")
    form_preference = relationship("FormPreference", back_populates="selected_by_users")