from dataclasses import dataclass
from datetime import datetime
from uuid import UUID

from .email import Email
from .validation_code import ValidationCode

@dataclass(frozen=True)     
class EmailValidation:
    id : UUID
    email: Email
    code: ValidationCode
    revoked: bool
    expires_at: datetime  

    def is_revoked(self) -> bool:
        """Checks if the code has been revoked."""
        return self.revoked

    def is_expired(self) -> bool:
        """Checks if the code has passed its expiration date."""
        return datetime.utcnow() > self.expires_at

    def matches(self, typed_code: str) -> bool:
        """Checks if the code entered by the user matches the stored code."""
        return self.code == typed_code