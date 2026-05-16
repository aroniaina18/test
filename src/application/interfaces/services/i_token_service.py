from abc import ABC, abstractmethod


class ITokenRepository(ABC):
    @abstractmethod
    def generate_token(self, user_id: int) -> str:
        pass

    @abstractmethod
    def validate_token(self, token: str) -> int:
        pass