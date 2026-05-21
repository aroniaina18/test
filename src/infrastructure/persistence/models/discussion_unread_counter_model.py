import uuid
from sqlalchemy import ForeignKey, Integer, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ...database.sqlalchemy_config import Base
from .user_model import UserORM
from .discussion_model import DiscussionORM

class DiscussionUnreadCounterORM(Base):
    """
    ORM model to store pre-calculated unread message counters.
    Maps to the 'discussion_unread_counters' table.
    Uses a composite primary key to naturally avoid duplicates and optimize index space.
    """
    __tablename__ = "discussion_unread_counters"

    id_discussion: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("discussions.id", ondelete="CASCADE"), 
        primary_key=True
    )
    id_user: Mapped[uuid.UUID] = mapped_column(
        ForeignKey("users.id", ondelete="CASCADE"), 
        primary_key=True
    )
    
    unread_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)

    discussion: Mapped["DiscussionORM"] = relationship("DiscussionORM", foreign_keys=[id_discussion])
    user: Mapped["UserORM"] = relationship("UserORM", foreign_keys=[id_user])