# src/infrastructure/persistence/models/collector_model.py

import uuid
from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from .user_model import UserORM
from .mixins import EnterpriseAttributesMixin

class CollectorORM(UserORM, EnterpriseAttributesMixin):
    """
    ORM model for Collectors.
    Maps to the 'collectors' table and shares enterprise attributes.
    """
    __tablename__ = "collectors"

    id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), primary_key=True)

    __mapper_args__ = {
        "polymorphic_identity": "collector",
    }