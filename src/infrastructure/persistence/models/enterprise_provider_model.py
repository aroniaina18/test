# src/infrastructure/persistence/models/enterprise_provider_model.py

import uuid
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from .user_model import UserORM
from .mixins import EnterpriseAttributesMixin

class EnterpriseProviderORM(UserORM, EnterpriseAttributesMixin):
    """
    ORM model for enterprise providers.
    Maps to the 'enterprise_providers' table and shares enterprise attributes.
    """
    __tablename__ = "enterprise_providers"

    id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), primary_key=True)

    __mapper_args__ = {
        "polymorphic_identity": "enterprise_provider",
    }   