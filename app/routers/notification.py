from fastapi import APIRouter

router = APIRouter(
    prefix="/notifications",
    tags=["Notifications"]
)


@router.get("/")
def get_notifications():

    return {
        "message": "User notifications"
    }


@router.put("/{notification_id}/read")
def mark_as_read(notification_id: str):

    return {
        "message": f"Notification {notification_id} marked as read"
    }