from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.base import UUIDMixin, TimeStampMixin


class UserProfile(
    Base,
    UUIDMixin,
    TimeStampMixin
):
    __tablename__ = "user_profiles"

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id"),
        unique=True
    )

    bio: Mapped[str] = mapped_column(
        Text,
        nullable=True
    )

    profile_image: Mapped[str] = mapped_column(
        String(255),
        nullable=True
    )

    cover_image: Mapped[str] = mapped_column(
        String(255),
        nullable=True
    )

    location: Mapped[str] = mapped_column(
        String(150),
        nullable=True
    )

    website: Mapped[str] = mapped_column(
        String(255),
        nullable=True
    )

    user = relationship(
        "User",
        back_populates="profile"
    )