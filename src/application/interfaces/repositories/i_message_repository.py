from abc import ABC, abstractmethod

from ....domain.entities import Message

class IMessageRepository(ABC):
    @abstractmethod
    def add(self, message: Message) -> None:
        pass