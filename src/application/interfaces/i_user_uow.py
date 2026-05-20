from abc import ABC, abstractmethod

from .repositories import (
    IRegistrationRepository,
    ITokenRepository,
    IUserRepository,
    IValidationCodeRepository,
)


class IUserUOW(ABC):
    """Interface for the User Unit of Work pattern to manage database transactions."""

    registration_repository: IRegistrationRepository
    user_repository: IUserRepository
    validation_code_repository: IValidationCodeRepository
    token_repository: ITokenRepository

    @abstractmethod
    def __enter__(self) -> 'IUserUOW':
        """Enter the runtime context and return the unit of work instance."""
        pass

    @abstractmethod
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exit the runtime context and handle cleanup or rollback on failure."""
        pass

    @abstractmethod
    def commit(self):
        """Commit the current transaction to save all changes."""
        pass

    @abstractmethod
    def rollback(self):
        """Roll back the current transaction to discard all changes."""
        pass