from pydantic import BaseModel, Field, EmailStr

class RegisterUserReq(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(..., min_length=6)

class LoginUserReq(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)