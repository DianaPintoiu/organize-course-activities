from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import user_form_preferences as models
from app.schemas import user_form_preferences as schemas

router = APIRouter(prefix="/user-form-preferences", tags=["User Form Preferences"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.UserFormPreferenceOut)
def create(pref: schemas.UserFormPreferenceCreate, db: Session = Depends(get_db)):
    db_pref = models.UserFormPreference(**pref.dict())
    db.add(db_pref)
    db.commit()
    db.refresh(db_pref)
    return db_pref

@router.get("/", response_model=list[schemas.UserFormPreferenceOut])
def read_all(db: Session = Depends(get_db)):
    return db.query(models.UserFormPreference).all()