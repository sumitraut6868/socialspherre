from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.base import UUIDMixin, TimeStampMixin


class Conversation(Base, UUIDMixin, TimeStampMixin):
    __tablename__ = "conversations"

    title: Mapped[str] = mapped_column(
        String(150),
        nullable=True
    )

    conversation_type: Mapped[str] = mapped_column(
        String(20),
        default="private"
    )