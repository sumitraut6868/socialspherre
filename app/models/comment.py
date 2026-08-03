from sqlalchemy import Text, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.base import UUIDMixin, TimeStampMixin


class Comment(Base, UUIDMixin, TimeStampMixin):
    __tablename__ = "comments"

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )

    post_id: Mapped[str] = mapped_column(
        ForeignKey("posts.id")
    )

    comment: Mapped[str] = mapped_column(
        Text
    )

    user = relationship("User")
    post = relationship("Post", back_populates="comments")