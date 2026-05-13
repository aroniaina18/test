from dataclasses import dataclass

from .base import ProviderBase
from ..value_objects import CinNumber

@dataclass
class IndividualProvider(ProviderBase):
    """Provider category backed by an individual person."""

    last_name: str
    first_name: str
    cin_number: CinNumber
    address: str
    description: str
