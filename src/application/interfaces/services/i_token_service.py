from abc import ABC, abstractmethod



class ITokenService(ABC):
    """Interface for handling token generation and token management services."""

    @abstractmethod
    def generate_token(self, user_id: int) -> str:
        """Generate a token response for a specific user."""
        pass