from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.base import UUIDMixin, TimeStampMixin


class Reel(Base, UUIDMixin, TimeStampMixin):
    __tablename__ = "reels"

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )

    video_url: Mapped[str] = mapped_column(
        String(500)
    )

    caption: Mapped[str] = mapped_column(
        Text,
        nullable=True
    )