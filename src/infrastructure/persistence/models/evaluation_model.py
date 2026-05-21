# src/infrastructure/persistence/models/evaluation_model.py

import uuid
from sqlalchemy import ForeignKey, String, Float, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ...database.sqlalchemy_config import Base
from .user_model import UserORM

class EvaluationORM(Base):
    """
    ORM model for Evaluations.
    Maps to the 'evaluations' table.
    """
    __tablename__ = "evaluations"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    assessor_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    assessee_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), nullable=False)
    
    score: Mapped[float] = mapped_column(Float, nullable=False)
    comment: Mapped[str] = mapped_column(String(500), nullable=True)

    assessor: Mapped["UserORM"] = relationship(
        "UserORM", 
        foreign_keys=[assessor_id],
        lazy="selectin"  
    )
    
    assessee: Mapped["UserORM"] = relationship(
        "UserORM", 
        foreign_keys=[assessee_id],
        lazy="selectin"
    )