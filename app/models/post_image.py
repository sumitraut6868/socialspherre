from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.base import UUIDMixin


class PostImage(Base, UUIDMixin):
    __tablename__ = "post_images"

    post_id: Mapped[str] = mapped_column(
        ForeignKey("posts.id")
    )

    image_url: Mapped[str] = mapped_column(
        String(500)
    )

    post = relationship("Post", back_populates="images")