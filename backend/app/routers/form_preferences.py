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

# create a new form preference
@router.post("/", response_model=schemas.FormPreferenceOut)
def create(pref: schemas.FormPreferenceCreate, db: Session = Depends(get_db)):
    return crudfm.create_form_preference(db, pref)

# read all form preferences
@router.get("/", response_model=list[schemas.FormPreferenceOut])
def read_all(db: Session = Depends(get_db)):
    return crudfm.get_all_form_preferences(db)

# update form preference by id
@router.put("/{pref_id}", response_model=schemas.FormPreferenceOut)
def update(pref_id: int, pref: schemas.FormPreferenceCreate, db: Session = Depends(get_db)):
    return crudfm.update_form_preference(db, pref_id, pref)

# delete form preference by id
@router.delete("/{pref_id}", response_model=schemas.FormPreferenceOut)
def delete(pref_id: int, db: Session = Depends(get_db)):
    db_pref = crudfm.get_form_preference_by_id(db, pref_id)
    if not db_pref:
        return {"message": "Form preference not found"}
    return db_pref