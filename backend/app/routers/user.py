import csv
import io
from typing import List, Optional
from fastapi import APIRouter, BackgroundTasks, Body, Depends, File, HTTPException, UploadFile
import pandas as pd
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.user import UserCreate, UserOut, EmailList
from app.crud import user as crud_user
from app.models.activity import Activities
from app.models.user_activity_preferences import UserActivityPreferences
from app.models.user_form_preferences import UserFormPreference
from app.models.form_preferences import FormPreference
from app.schemas.preferences import PreferenceSubmission
from app.models.user import User
from app.utils.email import send_custom_email
import os

# login url
LOGIN_URL = os.getenv("LOGIN_URL", "http://localhost:4200/login")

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

# post new student
@router.post("/students", response_model=UserOut)
def create_student(user: UserCreate, db: Session = Depends(get_db)):
    # Check if user already exists
    existing_user = crud_user.get_user_by_email(db, user.email)
    if existing_user:
        raise HTTPException(status_code=400, detail="User with this email already exists")
    # hash password
    user.password_hash = crud_user.hash_password(user.password_hash)
    # Create new user
    return crud_user.create_user(db, user)

# upload students from csv
@router.post("/students/upload", response_model=list[UserOut])
def upload_students(
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    if not file:
        raise HTTPException(status_code=400, detail="No file provided")

    filename = file.filename.lower()
    created_users = []

    # Clear existing student users
    crud_user.delete_all_students(db)

    if filename.endswith(".csv"):
        content = file.file.read()
        try:
            decoded = content.decode("utf-8")
        except UnicodeDecodeError:
            decoded = content.decode("latin1")

        csv_reader = csv.DictReader(io.StringIO(decoded, newline=''), skipinitialspace=True)

        for row in csv_reader:
            firstname = row.get('firstname') or row.get('First Name')
            lastname = row.get('lastname') or row.get('Last Name')
            email = row.get('email') or row.get('Email') or row.get('Email address') or row.get('Email Address') or row.get('email address')
            if not (firstname and lastname and email):
                continue

            if crud_user.get_user_by_email(db, email):
                continue

            user = UserCreate(
                email=email.strip(),
                firstname=firstname.strip(),
                lastname=lastname.strip(),
                password_hash=crud_user.hash_password("chang3M3"),
                role="student"
            )
            created_users.append(crud_user.create_user(db, user))

    elif filename.endswith(".xlsx"):
        try:
            df = pd.read_excel(file.file)
        except Exception as e:
            raise HTTPException(status_code=400, detail=f"Failed to read Excel file: {str(e)}")
        print(f"Processing {len(df)} rows from Excel file")
        for _, row in df.iterrows():
            firstname = row.get('firstname') or row.get('First Name') or row.get('First name') or row.get('first name') or row.get('FirstName') or row.get('firstName')
            lastname = row.get('lastname') or row.get('Last Name') or row.get('Last name') or row.get('last name') or row.get('LastName') or row.get('lastName')
            email = row.get('email') or row.get('Email') or row.get('Email address') or row.get('Email Address') or row.get('email address')
            if not (firstname and lastname and email):
                continue
            if crud_user.get_user_by_email(db, email):
                continue

            user = UserCreate(
                email=email.strip(),
                firstname=firstname.strip(),
                lastname=lastname.strip(),
                password_hash=crud_user.hash_password("chang3M3"),
                role="student"
            )
            created_users.append(crud_user.create_user(db, user))
    else:
        raise HTTPException(status_code=400, detail="Unsupported file format. Use .csv or .xlsx")

    file.file.close()

    if not created_users:
        raise HTTPException(status_code=400, detail="No valid users created")

    # Send welcome emails
    background_tasks.add_task(
        send_custom_email,
        to=[u.email for u in created_users],
        subject="Welcome to the Course",
        body=f"You have been successfully registered. Visit {LOGIN_URL} to log in and set your preferences."
    )

    return created_users


# get student by id
@router.get("/students/{user_id}", response_model=UserOut)
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    user = crud_user.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

# get prof/ta by id
@router.get("/prof/{user_id}", response_model=UserOut)
def get_ta_by_id(user_id: int, db: Session = Depends(get_db)):
    user = crud_user.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    if user.role not in ["ta", "professor"]:
        raise HTTPException(status_code=404, detail="User is not a TA or Professor")
    return user

# get student form preference by id
@router.get("/student/preferences/{user_id}")
def get_student_form_preferences(user_id: int, db: Session = Depends(get_db)):
    user = crud_user.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    # Fetching form preferences
    form_texts = (
        db.query(FormPreference.text)
        .join(UserFormPreference, FormPreference.form_preferences_id == UserFormPreference.form_preferences_id)
        .filter(UserFormPreference.user_id == user_id)
        .all()
    )
    print(form_texts)
    if not form_texts:
        return None
    else:
        return [f.text for f in form_texts]

# get person preferences by id
@router.get("/student/person-preferences/{user_id}")
def get_student_person_preferences(user_id: int, db: Session = Depends(get_db)):
    user = crud_user.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    # Fetching person preferences
    person_preferences = user.preference_person if user.preference_person else None
    return person_preferences

# get selected activities by id
@router.get("/student/selected-activities/{user_id}")
def get_student_activity_preferences(user_id: int, db: Session = Depends(get_db)):
    user = crud_user.get_user_by_id(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Fetching activity preferences
    activity_names = (
        db.query(Activities.name)
        .join(UserActivityPreferences, Activities.activity_id == UserActivityPreferences.activity_id)
        .filter(UserActivityPreferences.user_id == user_id)
        .all()
    )
    print(activity_names)
    if not activity_names:
        return None
    else:
        return [a.name for a in activity_names]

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

# get users who didn't submit preferences
@router.get("/student/no-submissions", response_model=list[UserOut])
def get_students_without_preferences(db: Session = Depends(get_db)):
    print("Fetching students without preferences")
    return crud_user.get_students_without_preferences(db)

# send email reminders
@router.post("/send-reminder")
def remind_students(
    background_tasks: BackgroundTasks,
    payload: EmailList,
    db: Session = Depends(get_db)
):
    emails = payload.emails
    
    if not emails:
        raise HTTPException(status_code=404, detail="No students to remind.")

    for email in emails:
        background_tasks.add_task(
            send_custom_email,
            to=email,
            subject="Reminder to submit your preferences",
            body="Remember to include your preferences. Visit: http://localhost:4200/login to submit your preferences."
        )

    return {"message": f"Reminder emails sent to {len(emails)} student(s)."}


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
