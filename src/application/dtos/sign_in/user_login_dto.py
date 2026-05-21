from dataclasses import dataclass
from uuid import UUID

@dataclass(frozen=True)
class UserLoginDTO:
    email: str
    password: str


class TokenOutput:
    refresh_token: UUID
    access_token: str