from sqlalchemy import ForeignKey, Text, Boolean
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.base import UUIDMixin, TimeStampMixin


class Message(Base, UUIDMixin, TimeStampMixin):
    __tablename__ = "messages"

    conversation_id: Mapped[str] = mapped_column(
        ForeignKey("conversations.id")
    )

    sender_id: Mapped[str] = mapped_column(
        ForeignKey("users.id")
    )

    message: Mapped[str] = mapped_column(
        Text
    )

    is_read: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )