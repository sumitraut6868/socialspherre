from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.like import Like

router = APIRouter(
    prefix="/likes",
    tags=["Likes"]
)


@router.post("/{post_id}")
def like_post(
    post_id: str,
    db: Session = Depends(get_db)
):

    like = Like(
        user_id="CURRENT_USER_ID",
        post_id=post_id
    )

    db.add(like)
    db.commit()

    return {
        "message": "Post liked"
    }


@router.delete("/{post_id}")
def unlike_post(
    post_id: str,
    db: Session = Depends(get_db)
):

    like = db.query(Like).filter(
        Like.user_id == "CURRENT_USER_ID",
        Like.post_id == post_id
    ).first()

    if like:
        db.delete(like)
        db.commit()

    return {
        "message": "Post unliked"
    }