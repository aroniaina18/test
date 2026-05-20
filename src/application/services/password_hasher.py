from abc import ABC, abstractmethod


class IPasswordHasher(ABC):
    """Interface for password hashing and verification services."""

    @abstractmethod
    def hash_password(self, password: str) -> str:
        """Hash a plain text password using a secure cryptographic algorithm."""
        pass

    @abstractmethod
    def verify_password(self, password: str, hashed_password: str) -> bool:
        """Verify a plain text password against an existing cryptographic hash."""
        pass