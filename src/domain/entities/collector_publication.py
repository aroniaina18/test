from dataclasses import dataclass

from .attributes import PublicationAttributes
from .collector import Collector
from ..exceptions import AccessDeniedException

@dataclass
class CollectorPublication(PublicationAttributes):

    def __post_init__(self):
            if not self.is_collector(self.sender):
                 raise AccessDeniedException()

    @staticmethod
    def is_collector(someone) -> bool:
        return isinstance(someone, Collector)