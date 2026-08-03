from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.base import UUIDMixin


class SavedPost(Base, UUIDMixin):
    __tablename__ = "saved_posts"

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )

    post_id: Mapped[str] = mapped_column(
        ForeignKey("posts.id")
    )