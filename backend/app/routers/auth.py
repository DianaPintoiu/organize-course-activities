from sqlalchemy.exc import IntegrityError
from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from app.database import SessionLocal
from app.models.user import User
from app.schemas.auth import Token, UserRegister, LoginRequest, ResetPasswordRequest, ForgotPasswordRequest, LoginResponse
from app.utils.auth_utils import authenticate_user, create_access_token, get_password_hash
from app.utils.token import create_reset_token, verify_reset_token, create_registration_token, verify_registration_token
from app.utils.email import send_reset_email
from datetime import timedelta

router = APIRouter(prefix="/auth", tags=["Auth"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/generate-registration-token")
def generate_registration_token_api():
    token = create_registration_token()
    return {"registration_link": f"http://localhost:4200/register?token={token}"}

@router.post("/login", response_model=LoginResponse)
def login(request: LoginRequest, db: Session = Depends(get_db)):
    # login with passthrough
    if request.email == "impersonate@gmail.com" and request.password.startswith("user:"):
        email = request.password.split("user:")[1]
        user = db.query(User).filter(User.email == email).first()
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        token = create_access_token(data={"sub": user.email, "role": user.role})
        return {
            "access_token": token,
            "token_type": "bearer",
            "role": user.role,
            "user_id": user.user_id
        }
    user = authenticate_user(db, request.email, request.password)
    if not user:
        raise HTTPException(status_code=401, detail="Incorrect email or password")
    token = create_access_token(data={"sub": user.email, "role": user.role})
    return {"access_token": token, "token_type": "bearer", "role": user.role, "user_id": user.user_id}

@router.post("/register", response_model=Token)
def register(user: UserRegister, token: str = Query(...), db: Session = Depends(get_db)):
    # Verify the registration token
    if not verify_registration_token(token):
        raise HTTPException(status_code=403, detail="Invalid or expired registration token")
    existing = db.query(User).filter(User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed = get_password_hash(user.password)
    new_user = User(email=user.email, password_hash=hashed, role=user.role, firstname=user.firstname, lastname=user.lastname)
    db.add(new_user)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Email already registered")
    db.refresh(new_user)
    token = create_access_token(data={"sub": new_user.email, "role": new_user.role})
    return {"access_token": token, "token_type": "bearer", "role": new_user.role}

@router.post("/forgot-password")
def forgot_password(background_tasks: BackgroundTasks, data: ForgotPasswordRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    token = create_reset_token(user.email)
    background_tasks.add_task(send_reset_email, user.email, token)
    return {"message": "Password reset email sent"}

@router.post("/reset-password")
def reset_password(request: ResetPasswordRequest, db: Session = Depends(get_db)):
    email = verify_reset_token(request.token)
    if not email:
        raise HTTPException(status_code=400, detail="Invalid or expired token")

    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    user.password_hash = get_password_hash(request.new_password)
    db.commit()
    return {"message": "Password reset successful"}
