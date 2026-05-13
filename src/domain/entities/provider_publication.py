from dataclasses import dataclass
from typing import Union

from .attributes import PublicationAttributes
from .base import ProviderBase
from ..exceptions import AccessDeniedException

@dataclass
class ProviderPublication(PublicationAttributes):
    photo: Union[str, bytes]

    def __post_init__(self):
            if not self.is_provider(self.sender):
                 raise AccessDeniedException()

    @staticmethod
    def is_provider(someone) -> bool:
        return isinstance(someone, ProviderBase)