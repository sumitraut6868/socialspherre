from fastapi import APIRouter

router = APIRouter(
    prefix="/follow",
    tags=["Follow"]
)


@router.post("/{user_id}")
def follow_user(user_id: str):

    return {
        "message": f"Followed user {user_id}"
    }


@router.delete("/{user_id}")
def unfollow_user(user_id: str):

    return {
        "message": f"Unfollowed user {user_id}"
    }