from fastapi import APIRouter

router = APIRouter(
    prefix="/stories",
    tags=["Stories"]
)


@router.get("/")
def get_stories():
    return {
        "message": "List of active stories"
    }


@router.post("/")
def create_story():
    return {
        "message": "Story created"
    }