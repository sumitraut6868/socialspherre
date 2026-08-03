from fastapi import APIRouter

router = APIRouter(
    prefix="/reels",
    tags=["Reels"]
)


@router.get("/")
def get_reels():
    return {
        "message": "Trending reels"
    }


@router.post("/")
def create_reel():
    return {
        "message": "Reel uploaded"
    }