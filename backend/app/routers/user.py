from fastapi import APIRouter, Body, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.user import UserCreate, UserOut
from app.crud import user as crud_user
from app.models.activity import Activities
from app.models.user_activity_preferences import UserActivityPreferences
from app.models.user_form_preferences import UserFormPreference
from app.models.form_preferences import FormPreference
from app.schemas.preferences import PreferenceSubmission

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

# get student by id
@router.get("/students/{user_id}", response_model=UserOut)
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    user = crud_user.get_user_by_id(db, user_id)
    if not user:
        return {"message": "User not found"}
    return user

# get all student preferences including activities, forms, person and ta from frontend
@router.post("/student/submit-preferences/{user_id}")
def post_student_preferences(
    user_id: int,
    payload: PreferenceSubmission = Body(...),
    db: Session = Depends(get_db)
):
    result = crud_user.save_student_preferences(db, user_id, payload)
    if not result:
        return {"message": "User not found"}
    return {"message": "Preferences submitted successfully"}

@router.get("/student/submitted-preferences", response_model=list[UserOut])
def get_all_student_preferences(db: Session = Depends(get_db)):
    return crud_user.get_all_student_preferences(db)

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
