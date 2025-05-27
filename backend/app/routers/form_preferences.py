from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import form_preferences as models
from app.schemas import form_preferences as schemas
from app.crud import form_preferences as crudfm

router = APIRouter(prefix="/form-preferences", tags=["Form Preferences"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=schemas.FormPreferenceOut)
def create(pref: schemas.FormPreferenceCreate, db: Session = Depends(get_db)):
    return crudfm.create_form_preference(db, pref)

@router.get("/", response_model=list[schemas.FormPreferenceOut])
def read_all(db: Session = Depends(get_db)):
    return crudfm.get_all_form_preferences(db)