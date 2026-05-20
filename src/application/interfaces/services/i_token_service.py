from abc import ABC, abstractmethod

from ...dtos import TokenResponseDTO


class ITokenService(ABC):
    """Interface for handling token generation and token management services."""

    @abstractmethod
    def generate_token(self, user_id: int) -> TokenResponseDTO:
        """Generate a token response for a specific user."""
        pass