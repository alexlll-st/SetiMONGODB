from pydantic import BaseModel
from typing import List,Optional
from beanie import Document
from sqlmodel import JSON,SQLModel,Field,Column
class Event(Document):
    title: str
    image: str
    description: str
    tags: List[str]
    location: str
    class Config:
        schema_extra = {
                "example": {
                "title": "FastAPI Book Launch",
                "image": "https:// linktomyimage.com / image.png",
                "description": "We will be discussingthe contents of the FastAPI book inthis event.Ensure to come with yourown copy to win gifts!",
                 "tags": ["python", "fastapi", "book","launch"],
                "location": "Google Meet"
            }
        }
    class Settings:
        name = "events"
class EventUpdate(BaseModel):
    title: Optional[str]
    image: Optional[str]
    description: Optional[str]
    tags:Optional[List[str]]
    location:Optional[str]
    class Config:
        schema_extra = {
            "example":{
                "title":"FastAPI Book Launch",
                "image": "https: //linktomyimage.com/image.png",
                "description": "We will be discussingthe contents of the FastAPI book in this event. Ensure to come with yourown copy to win gifts!",
                "tags": ["python", "fastapi","book","launch"],
                "location":"Goodle Meet"
            }
        }

