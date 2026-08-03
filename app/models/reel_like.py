from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.base import UUIDMixin


class ReelLike(Base, UUIDMixin):
    __tablename__ = "reel_likes"

    reel_id: Mapped[str] = mapped_column(
        ForeignKey("reels.id")
    )

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )