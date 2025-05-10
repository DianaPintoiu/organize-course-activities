from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import form_preferences as models
from app.schemas import form_preferences as schemas

router = APIRouter(prefix="/form-preferences", tags=["Form Preferences"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.FormPreferenceOut)
def create(pref: schemas.FormPreferenceCreate, db: Session = Depends(get_db)):
    db_pref = models.FormPreference(**pref.dict())
    db.add(db_pref)
    db.commit()
    db.refresh(db_pref)
    return db_pref

@router.get("/", response_model=list[schemas.FormPreferenceOut])
def read_all(db: Session = Depends(get_db)):
    return db.query(models.FormPreference).all()