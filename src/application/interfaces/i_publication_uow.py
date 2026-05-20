from abc import ABC, abstractmethod

from .repositories import IPublicationRepository, IUserRepository


class IPublicationUnitOfWork(ABC):
    """Interface for the Publication Unit of Work pattern to manage transactions."""

    publication_repository: IPublicationRepository
    user_repository: IUserRepository

    @abstractmethod
    def __enter__(self) -> 'IPublicationUnitOfWork':
        """Enter the runtime context related to this object for transaction management."""
        pass

    @abstractmethod
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exit the runtime context, handling rollbacks if an exception occurred."""
        pass

    @abstractmethod
    def commit(self):
        """Commit the current transaction to save all changes."""
        pass

    @abstractmethod
    def rollback(self):
        """Roll back the current transaction to discard all changes."""
        pass