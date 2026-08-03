from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.models.post import Post
from app.models.report import Report

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)

# Dashboard API
@router.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):

    total_users = db.query(User).count()
    total_posts = db.query(Post).count()
    total_reports = db.query(Report).count()

    return {
        "total_users": total_users,
        "total_posts": total_posts,
        "total_reports": total_reports
    }

@router.get("/users")
def get_users(
    db: Session = Depends(get_db)
):
    return db.query(User).all()


# Ban User
@router.put("/ban/{user_id}")
def ban_user(
    user_id: str,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.is_active = False
    db.commit()

    return {"message": "User banned"}


# Unban User
@router.put("/unban/{user_id}")
def unban_user(
    user_id: str,
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user.is_active = True
    db.commit()

    return {"message": "User activated"}

@router.delete("/posts/{post_id}")
def delete_post(
    post_id: str,
    db: Session = Depends(get_db)
):

    post = db.query(Post).filter(
        Post.id == post_id
    ).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")

    db.delete(post)

    db.commit()

    return {

        "message": "Post deleted"

    }
@router.get("/reports")
def reports(
    db: Session = Depends(get_db)
):

    return db.query(Report).all()