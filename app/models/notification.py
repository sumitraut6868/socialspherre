from sqlalchemy import ForeignKey, String, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.base import UUIDMixin, TimeStampMixin


class Notification(Base, UUIDMixin, TimeStampMixin):
    __tablename__ = "notifications"

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )

    title: Mapped[str] = mapped_column(
        String(255)
    )

    message: Mapped[str] = mapped_column(
        String(500)
    )

    is_read: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )