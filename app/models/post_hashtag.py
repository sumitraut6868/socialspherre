from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class PostHashtag(Base):
    __tablename__ = "post_hashtags"

    post_id: Mapped[str] = mapped_column(
        ForeignKey("posts.id"),
        primary_key=True
    )

    hashtag_id: Mapped[str] = mapped_column(
        ForeignKey("hashtags.id"),
        primary_key=True
    )