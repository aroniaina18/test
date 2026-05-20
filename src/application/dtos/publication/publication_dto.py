from dataclasses import dataclass
from uuid import UUID
from typing import List, Optional, Union

from ....domain.enums.product_category import ProductCategory

@dataclass
class PublicationCreateInput:
    sender_id: UUID
    description: str
    category: List[ProductCategory]
    localisation: str
    quantity: Optional[str] = None
    photo: Optional[Union[str, bytes]] = None

@dataclass
class PublicationOutput:
    id: UUID
    sender_id: UUID
    sender_name: str
    description: str
    category: List[ProductCategory]
    localisation: str
    quantity: Optional[str]
    photo: Optional[Union[str, bytes]] = None