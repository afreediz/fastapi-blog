from pydantic import BaseModel, Field, EmailStr

class RegisterUserReq(BaseModel):
    name: str
    email: EmailStr
    password: str = Field(..., min_length=6)

class LoginUserReq(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)

class CreateBlogReq(BaseModel):
    name: str
    short_desc: str = Field(..., max_length=100)
    description: str