from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.base import UUIDMixin, TimeStampMixin


class StoryView(Base, UUIDMixin, TimeStampMixin):
    __tablename__ = "story_views"

    story_id: Mapped[str] = mapped_column(
        ForeignKey("stories.id")
    )

    viewer_id: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )