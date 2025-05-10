from sqlalchemy.orm import Session
from app.models.form_preferences import FormPreference
from app.schemas.form_preferences import FormPreferenceCreate

def create_form_preference(db: Session, pref: FormPreferenceCreate):
    db_pref = FormPreference(**pref.dict())
    db.add(db_pref)
    db.commit()
    db.refresh(db_pref)
    return db_pref

def get_all_form_preferences(db: Session):
    return db.query(FormPreference).all()