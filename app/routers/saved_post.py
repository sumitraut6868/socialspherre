from fastapi import APIRouter

router = APIRouter(
    prefix="/saved-posts",
    tags=["Saved Posts"]
)


@router.post("/{post_id}")
def save_post(post_id: str):

    return {
        "message": f"Saved post {post_id}"
    }


@router.get("/")
def my_saved_posts():

    return {
        "message": "List of saved posts"
    }