from abc import ABC
from dataclasses import dataclass

from .user_base import UserBase


@dataclass
class ProviderBase(UserBase, ABC):
    """Base role for users that act as providers."""

    pass
