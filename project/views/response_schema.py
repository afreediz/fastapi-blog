from pydantic import BaseModel

class LoginUserRes(BaseModel):
    name: str
    access_token: str

class RegisterUserRes(BaseModel):
    id: int