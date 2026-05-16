from abc import ABC, abstractmethod


class ITokenRepository(ABC):
    @abstractmethod
    def save_token(self, token: str) -> str:
        pass

    @abstractmethod
    def read_token(self) -> str:
        pass