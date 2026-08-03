from fastapi import APIRouter

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


@router.get("/me")
def profile():

    return {
        "message": "Protected User Profile"
    }