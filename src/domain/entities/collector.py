from dataclasses import dataclass

from .attributes import EnterpriseAttributes
from .base import UserBase


@dataclass
class Collector(EnterpriseAttributes, UserBase):
    """Enterprise user with the collector role."""

    pass
