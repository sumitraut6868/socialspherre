from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.post import Post
from app.schemas import PostCreate, PostUpdate

router = APIRouter(
    prefix="/posts",
    tags=["Posts"]
)


@router.post("/")
def create_post(
    request: PostCreate,
    db: Session = Depends(get_db)
):
    # Replace this with the authenticated user's ID later
    user_id = "CURRENT_USER_ID"

    post = Post(
        user_id=user_id,
        caption=request.caption,
        location=request.location,
        privacy=request.privacy
    )

    db.add(post)
    db.commit()
    db.refresh(post)

    return post


@router.get("/")
def get_posts(
    db: Session = Depends(get_db)
):
    return db.query(Post).all()


@router.get("/search/")
def search_posts(
    keyword: str,
    db: Session = Depends(get_db)
):
    return db.query(Post).filter(
        Post.caption.contains(keyword)
    ).all()


@router.get("/{post_id}")
def get_post(
    post_id: str,
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(
        Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    return post


@router.put("/{post_id}")
def update_post(
    post_id: str,
    request: PostUpdate,
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(
        Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    if request.caption is not None:
        post.caption = request.caption

    if request.location is not None:
        post.location = request.location

    if request.privacy is not None:
        post.privacy = request.privacy

    db.commit()
    db.refresh(post)

    return post


@router.delete("/{post_id}")
def delete_post(
    post_id: str,
    db: Session = Depends(get_db)
):
    post = db.query(Post).filter(
        Post.id == post_id
    ).first()

    if not post:
        raise HTTPException(
            status_code=404,
            detail="Post not found"
        )

    db.delete(post)
    db.commit()

    return {
        "message": "Post deleted successfully"
    }
