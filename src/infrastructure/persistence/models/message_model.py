# src/infrastructure/persistence/models/message_model.py

import uuid
from typing import Optional
from sqlalchemy import ForeignKey, Text, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ...database.sqlalchemy_config import Base
from .discussion_model import DiscussionORM
from .user_model import UserORM

class MessageORM(Base):
    """
    ORM model for Messages.
    Maps to the 'messages' table.
    """
    __tablename__ = "messages"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    id_discussion: Mapped[uuid.UUID] = mapped_column(ForeignKey("discussions.id", ondelete="CASCADE"), nullable=False)
    
    sender_id: Mapped[Optional[uuid.UUID]] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
    
    content: Mapped[str] = mapped_column(Text, nullable=False)

    discussion: Mapped["DiscussionORM"] = relationship(
        "DiscussionORM",
        foreign_keys=[id_discussion],
        lazy="selectin"
    )

    sender: Mapped[Optional["UserORM"]] = relationship(
        "UserORM",
        foreign_keys=[sender_id],
        lazy="selectin"
    )