# src/infrastructure/persistence/models/user_model.py

import uuid
from typing import List, Optional
from sqlalchemy import String, Float, UUID, Enum
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column

from ...database.sqlalchemy_config import Base
from ....domain.enums import ProductCategory

class UserORM(Base):
    """
    Base ORM model for all authentication-capable actors.
    Maps to the 'users' table.
    """
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)
    
    phone: Mapped[List[str]] = mapped_column(ARRAY(String(20)), nullable=False)
    
    password: Mapped[str] = mapped_column(String(255), nullable=False)
    
    score: Mapped[Optional[float]] = mapped_column(Float, nullable=True)
    
    product_category: Mapped[List[ProductCategory]] = mapped_column(
        ARRAY(Enum(ProductCategory, native_enum=False)), 
        nullable=False
    )
    
    user_type: Mapped[str] = mapped_column(String(50), nullable=False)

    __mapper_args__ = {
        "polymorphic_on": "user_type",
        "polymorphic_identity": "user",
    }