from dataclasses import dataclass
from uuid import UUID

from ..base import UserBase
from ...enums import ProductCategory

@dataclass
class PublicationAttributes:
    id: UUID
    sender: UserBase
    description: str
    category: list[ProductCategory]
    localisation: str 
    quantity : str | None