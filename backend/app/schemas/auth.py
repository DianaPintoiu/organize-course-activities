from pydantic import BaseModel, EmailStr

class Token(BaseModel):
    access_token: str
    token_type: str
    role: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str
    role: str
    user_id: int

class UserRegister(BaseModel):
    email: str
    password: str
    firstname: str
    lastname: str
    role: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str

class ForgotPasswordRequest(BaseModel):
    email: EmailStr