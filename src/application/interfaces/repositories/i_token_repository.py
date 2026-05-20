from abc import ABC, abstractmethod


class ITokenRepository(ABC):
    @abstractmethod
    def save(self, id_user:str, token: str) -> str:
        pass

    @abstractmethod
    def read(self, id_user: str) -> str:
        pass