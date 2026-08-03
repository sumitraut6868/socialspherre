from pydantic import BaseModel
from datetime import datetime


class CommentCreate(BaseModel):
    comment: str


class CommentResponse(BaseModel):
    id: str
    comment: str
    user_id: str
    post_id: str
    created_at: datetime

    class Config:
        from_attributes = True