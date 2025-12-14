from pydantic import BaseModel
from typing import Optional

class User(BaseModel):
    username: str
    email: str
    password: str

class Login(BaseModel):
    email: str
    password: str

class Post(BaseModel):
    image_url: str
    caption: str

class Comment(BaseModel):
    text: str
