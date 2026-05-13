from dataclasses import dataclass

from .base import RefreshTokenBase


@dataclass(frozen=True)
class RefreshToken(RefreshTokenBase):
    pass


@dataclass(frozen=True)
class RevokedRefreshToken(RefreshTokenBase):
    pass


@dataclass(frozen=True)
class ExpiredRefreshToken(RefreshTokenBase):
    pass
