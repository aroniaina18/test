from dataclasses import dataclass
from uuid import UUID
from datetime import datetime,timezone

@dataclass(frozen=True)
class TokenRefreshRequestInput:
    refresh_token: UUID
    user_id : UUID

dataclass(frozen=True)
class RefreshTokenOutput:
    id : UUID
    user_id: UUID
    family_id: UUID
    revoked: UUID
    expires_at: datetime

    @property
    def is_expired(self) -> bool:

        return datetime.now(timezone.utc) > self.expires_at

