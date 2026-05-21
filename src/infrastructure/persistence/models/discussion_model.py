# src/infrastructure/persistence/models/discussion_model.py

import uuid
from typing import List
from sqlalchemy import UUID, Index  
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import Mapped, mapped_column

from ...database.sqlalchemy_config import Base

class DiscussionORM(Base):
    """
    ORM model for Discussions.
    Maps to the 'discussions' table.
    """
    __tablename__ = "discussions"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    

    user_ids: Mapped[List[uuid.UUID]] = mapped_column(ARRAY(UUID(as_uuid=True)), nullable=False)


    __table_args__ = (
        Index(
            "idx_discussions_user_ids_gin", 
            "user_ids", 
            postgresql_using="gin"  
        ),
    )