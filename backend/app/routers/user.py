from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.user import UserCreate, UserOut
from app.crud import user as crud_user
from app.models.activity import Activities
from app.models.user_activity_preferences import UserActivityPreferences
from app.models.user_form_preferences import UserFormPreference
from app.models.form_preferences import FormPreference

router = APIRouter(prefix="/users", tags=["Users"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=UserOut)
def create(user: UserCreate, db: Session = Depends(get_db)):
    return crud_user.create_user(db, user)

@router.get("/", response_model=list[UserOut])
def read_users(db: Session = Depends(get_db)):
    return crud_user.get_users(db)

@router.get("/teaching-assistants")
def get_tas(db: Session = Depends(get_db)):
    return crud_user.get_ta_users(db)

@router.get("/students")
def get_tas(db: Session = Depends(get_db)):
    return crud_user.get_student_users(db)

@router.get("/{user_id}/preferences")
def get_user_preferences(user_id: int, db: Session = Depends(get_db)):
    # Activity preferences
    activity_names = (
        db.query(Activities.name)
        .join(UserActivityPreferences, Activities.activity_id == UserActivityPreferences.activity_id)
        .filter(UserActivityPreferences.user_id == user_id)
        .all()
    )

    # Form preferences
    form_texts = (
        db.query(FormPreference.text)
        .join(UserFormPreference, FormPreference.form_preferences_id == UserFormPreference.form_preferences_id)
        .filter(UserFormPreference.user_id == user_id)
        .all()
    )

    return {
        "user_id": user_id,
        "activity_preferences": [a.name for a in activity_names],
        "form_preferences": [f.text for f in form_texts]
    }
