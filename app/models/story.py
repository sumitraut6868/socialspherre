from datetime import datetime, timedelta

from sqlalchemy import ForeignKey, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.base import UUIDMixin, TimeStampMixin


class Story(Base, UUIDMixin, TimeStampMixin):
    __tablename__ = "stories"

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )

    media_url: Mapped[str] = mapped_column(
        String(500)
    )

    expires_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.utcnow() + timedelta(hours=24)
    )
    