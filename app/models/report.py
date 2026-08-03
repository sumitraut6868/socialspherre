from sqlalchemy import ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.base import UUIDMixin, TimeStampMixin


class Report(Base, UUIDMixin, TimeStampMixin):
    __tablename__ = "reports"

    reporter_id: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )

    post_id: Mapped[str] = mapped_column(
        ForeignKey("posts.id")
    )

    reason: Mapped[str] = mapped_column(
        Text
    )

    status: Mapped[str] = mapped_column(
        default="Pending"
    )