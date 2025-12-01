from pydantic import BaseModel
from typing import List

class GeneralRes(BaseModel):
    message: str

class LoginUserRes(BaseModel):
    name: str
    access_token: str

class Blog(BaseModel):
    name: str
    short_desc: str

class BlogsRes(BaseModel):
    blogs: List[Blog]

class BlogFullRes(Blog):
    description: str
