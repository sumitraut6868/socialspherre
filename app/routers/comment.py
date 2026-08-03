from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.comment import Comment
from app.models.post import Post
from app.schemas import CommentCreate

router = APIRouter(
    prefix="/comments",
    tags=["Comments"]
)


@router.post("/{post_id}")
def create_comment(
    post_id: str,
    request: CommentCreate,
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(Post.id == post_id).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    comment = Comment(
        user_id="CURRENT_USER_ID",
        post_id=post_id,
        comment=request.comment
    )

    db.add(comment)
    db.commit()
    db.refresh(comment)

    return comment