# src/infrastructure/persistence/models/invitation_model.py

import uuid
from sqlalchemy import ForeignKey, Enum, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ...database.sqlalchemy_config import Base
from .user_model import UserORM
from src.domain.enums.invitation_status import InvitationStatus 

class InvitationORM(Base):
    """
    ORM model for Invitations.
    Maps to the 'invitations' table.
    """
    __tablename__ = "invitations"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    sender_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    receiver_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    
    status: Mapped[InvitationStatus] = mapped_column(
        Enum(InvitationStatus, native_enum=True), 
        default=InvitationStatus.PENDING,
        nullable=False
    )

    sender: Mapped["UserORM"] = relationship(
        "UserORM", 
        foreign_keys=[sender_id],
        lazy="selectin"
    )
    
    receiver: Mapped["UserORM"] = relationship(
        "UserORM", 
        foreign_keys=[receiver_id],
        lazy="selectin"
    )