# src/infrastructure/persistence/models/individual_provider_model.py

import uuid
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from .user_model import UserORM

class IndividualProviderORM(UserORM):
    """
    ORM model for individual providers (Particuliers).
    Maps to the 'individual_providers' table.
    """
    __tablename__ = "individual_providers"

    id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), primary_key=True)
    
    last_name: Mapped[str] = mapped_column(String(100), nullable=False)
    first_name: Mapped[str] = mapped_column(String(100), nullable=False)
    
    cin_number: Mapped[str] = mapped_column(String(50), nullable=False,unique=True)
    
    address: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(String(1000), nullable=False)

    __mapper_args__ = {
        "polymorphic_identity": "individual_provider",
    }