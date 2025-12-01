from pydantic import BaseModel
from typing import List

class GeneralRes(BaseModel):
    message: str

class LoginUserRes(BaseModel):
    name: str
    access_token: str

class ProfileRes(BaseModel):
    name: str
    email: str

class Blog(BaseModel):
    id: int
    name: str
    short_desc: str

class BlogsRes(BaseModel):
    blogs: List[Blog]

class BlogFullRes(Blog):
    description: str
