from pydantic import BaseModel, EmailStr
from beanie import Document,Link
from typing import Optional, List
from models.events import Event
class User(Document):
    email: EmailStr
    password: str
    events: Optional[List[Link[Event]]]
    class Config:
        schema_extra = {
            "example": {
            "email": "fastapi@packt.com",
            "username": "strong!!!",
            "events": [],
            }
        }
class NewUser(User):
    pass
class UserSignIn(BaseModel):
    email: EmailStr
    password: str
