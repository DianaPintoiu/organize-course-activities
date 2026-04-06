from sqlalchemy import text
from sqlalchemy.orm import Session
from app.models.user import User
from app.models.user_form_preferences import UserFormPreference
from app.models.user_activity_preferences import UserActivityPreferences
from app.schemas.user import UserCreate

def create_user(db: Session, user: UserCreate):
    db_user = User(**user.dict())
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_users(db: Session):
    return db.query(User).all()

# get users with ta as their role
def get_ta_users(db: Session):
    return db.query(User).filter(User.role == 'ta').all()

# get users with student as their role
def get_student_users(db: Session):
    return db.query(User).filter(User.role == 'student').all()

def get_user_by_id(db: Session, user_id: int):
    return db.query(User).filter(User.user_id == user_id).first()

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def get_all_student_preferences(db: Session):
    return (
        db.query(User)
        .filter(User.role == "student")
        .filter(
            db.query(UserActivityPreferences)
            .filter(UserActivityPreferences.user_id == User.user_id)
            .exists()
        )
        .all()
    )

def get_students_without_preferences(db: Session):
    return (
        db.query(User)
        .filter(User.role == "student")
        .filter(
            ~db.query(UserActivityPreferences)
            .filter(UserActivityPreferences.user_id == User.user_id)
            .exists()
        )
        .all()
    )

def save_student_preferences(db: Session, user_id: int, payload):
    user = db.query(User).filter(User.user_id == user_id).first()
    if not user:
        return None

    # Update user fields
    user.teaching_assistant = payload.teachingAssistant
    user.preference_person = payload.preferredPersons
    db.commit()

    # Delete old preferences
    db.query(UserFormPreference).filter(UserFormPreference.user_id == user_id).delete()
    db.query(UserActivityPreferences).filter(UserActivityPreferences.user_id == user_id).delete()
    db.commit()

    # Insert new form preferences
    for form in payload.preferences:
        db.add(UserFormPreference(
            user_id=user_id,
            form_preferences_id=form.form_preferences_id
        ))

    # Insert new activity preferences
    for activity in payload.activities:
        db.add(UserActivityPreferences(
            user_id=user_id,
            activity_id=activity.activity_id
        ))

    db.commit()
    return user

def hash_password(password: str):
    from passlib.context import CryptContext
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    return pwd_context.hash(password)

def delete_all_students(db: Session):
    # Only do this once because students have preferences in other tables
    # This will delete all students and their preferences
    # db.execute(text("TRUNCATE TABLE \"user\" RESTART IDENTITY CASCADE;"))
    db.query(User).filter(User.role == 'student').delete()
    db.commit()