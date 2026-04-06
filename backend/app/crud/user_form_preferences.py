from sqlalchemy.orm import Session
from app.models.user_form_preferences import UserFormPreference
from app.schemas.user_form_preferences import UserFormPreferenceCreate

def create_user_form_preference(db: Session, pref: UserFormPreferenceCreate):
    db_pref = UserFormPreference(**pref.dict())
    db.add(db_pref)
    db.commit()
    db.refresh(db_pref)
    return db_pref

def get_all_user_form_preferences(db: Session):
    return db.query(UserFormPreference).all()