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

def update_form_preference(db: Session, pref_id: int, pref: FormPreferenceCreate):
    db_pref = db.query(FormPreference).filter(FormPreference.form_preferences_id == pref_id).first()
    if not db_pref:
        return None
    for key, value in pref.dict().items():
        setattr(db_pref, key, value)
    db.commit()
    db.refresh(db_pref)
    return db_pref

def delete_form_preference(db: Session, pref_id: int):
    db_pref = db.query(FormPreference).filter(FormPreference.form_preferences_id == pref_id).first()
    if not db_pref:
        return None
    db.delete(db_pref)
    db.commit()
    return db_pref