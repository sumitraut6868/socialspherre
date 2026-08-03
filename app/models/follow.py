from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.base import UUIDMixin, TimeStampMixin


class Follow(Base, UUIDMixin, TimeStampMixin):
    __tablename__ = "follows"

    follower_id: Mapped[str] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    following_id: Mapped[str] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )