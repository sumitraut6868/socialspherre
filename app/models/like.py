from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.base import UUIDMixin


class Like(Base, UUIDMixin):
    __tablename__ = "likes"

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )

    post_id: Mapped[str] = mapped_column(
        ForeignKey("posts.id")
    )

    user = relationship("User")
    post = relationship("Post", back_populates="likes")