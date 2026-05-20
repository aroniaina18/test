
from dataclasses import dataclass

@dataclass(frozen=True)
class TokenResponseDTO:
    access_token: str
    refresh_token: str
    token_type: str = "Bearer"  


@dataclass(frozen=True)
class RefreshTokenDTO:
    user_id : int
    refresh_token: str