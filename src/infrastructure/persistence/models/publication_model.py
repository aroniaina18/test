import uuid
from typing import List
from sqlalchemy import ForeignKey, String, Text, UUID, Enum
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ...database.sqlalchemy_config import Base
from .user_model import UserORM
from ....domain.enums import ProductCategory  

class PublicationORM(Base):
    """
    ORM model for Publications.
    Maps to the 'publications' table.
    Consolidates both collector and provider publications, 
    making the 'photo' column nullable.
    """
    __tablename__ = "publications"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    sender_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    
    description: Mapped[str] = mapped_column(Text, nullable=False)
    
    category: Mapped[List[ProductCategory]] = mapped_column(
        ARRAY(Enum(ProductCategory, native_enum=False)), 
        nullable=False
    )
    
    localisation: Mapped[str] = mapped_column(String(255), nullable=False)
    quantity: Mapped[str | None] = mapped_column(String(100), nullable=True)
    
    photo: Mapped[str | None] = mapped_column(Text, nullable=True)
    sender: Mapped["UserORM"] = relationship(
        "UserORM",
        foreign_keys=[sender_id],
        lazy="selectin"
    )