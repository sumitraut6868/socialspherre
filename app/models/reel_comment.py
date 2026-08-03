from sqlalchemy import ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.base import UUIDMixin, TimeStampMixin


class ReelComment(Base, UUIDMixin, TimeStampMixin):
    __tablename__ = "reel_comments"

    reel_id: Mapped[str] = mapped_column(
        ForeignKey("reels.id")
    )

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )

    comment: Mapped[str] = mapped_column(
        Text
    )