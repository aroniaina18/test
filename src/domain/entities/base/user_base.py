from abc import ABC
from dataclasses import dataclass
from uuid import UUID

from ...enums import ProductCategory
from ...value_objects import Email, MalagasyPhoneNumber


@dataclass
class UserBase(ABC):
    """Base for actors that can authenticate in the system."""

    id: UUID
    email: Email
    phone: list[MalagasyPhoneNumber]
    password : str
    score: float | None
    product_category: list[ProductCategory]

