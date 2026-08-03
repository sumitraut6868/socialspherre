from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.base import UUIDMixin, TimeStampMixin


class FriendRequest(Base, UUIDMixin, TimeStampMixin):
    __tablename__ = "friend_requests"

    sender_id: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )

    receiver_id: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="pending"
    )