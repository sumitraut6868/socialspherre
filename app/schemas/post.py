from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class PostCreate(BaseModel):
    caption: Optional[str] = None
    location: Optional[str] = None
    privacy: str = "public"


class PostUpdate(BaseModel):
    caption: Optional[str] = None
    location: Optional[str] = None
    privacy: Optional[str] = None


class PostResponse(BaseModel):
    id: str
    caption: Optional[str]
    location: Optional[str]
    privacy: str
    user_id: str
    created_at: datetime

    class Config:
        from_attributes = True
