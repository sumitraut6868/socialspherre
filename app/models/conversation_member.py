from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class ConversationMember(Base):
    __tablename__ = "conversation_members"

    conversation_id: Mapped[str] = mapped_column(
        ForeignKey("conversations.id"),
        primary_key=True
    )

    user_id: Mapped[str] = mapped_column(
        ForeignKey("users.id"),
        primary_key=True
    )