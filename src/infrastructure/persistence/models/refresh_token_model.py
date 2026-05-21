import uuid
from datetime import datetime, timezone, timedelta
from sqlalchemy import ForeignKey, Boolean, DateTime, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from ...database.sqlalchemy_config import Base
from ...config.settings import settings  
from .user_model import UserORM

class RefreshTokenORM(Base):
    """
    ORM model for Refresh Tokens.
    Maps to the 'refresh_tokens' table.
    Designed to support Refresh Token Rotation (RTR) via 'family_id'.
    """
    __tablename__ = "refresh_tokens"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    
    family_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False, default=uuid.uuid4)
    
    is_revoked: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), 
        default=lambda: datetime.now(timezone.utc), 
        nullable=False
    )
    
    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc) + timedelta(days=settings.REFRESH_TOKEN_DURATION_DAYS),
        nullable=False
    )

    user: Mapped["UserORM"] = relationship(
        "UserORM", 
        foreign_keys=[user_id],
        lazy="selectin"
    )

    @property
    def is_expired(self) -> bool:
        """
        Check if the token has expired based on the current UTC time.
        """
        return datetime.now(timezone.utc) > self.expires_at