from sqlalchemy.orm import Session
from app.models.user import User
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