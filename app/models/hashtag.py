from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.base import UUIDMixin


class Hashtag(Base, UUIDMixin):
    __tablename__ = "hashtags"

    name: Mapped[str] = mapped_column(
        String(100),
        unique=True
    )