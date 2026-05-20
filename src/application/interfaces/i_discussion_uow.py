from abc import ABC, abstractmethod

from .repositories.i_discussion_repository import IDiscussionRepository
from .repositories.i_message_repository import IMessageRepository
from .repositories.i_user_repository import IUserRepository


class IDiscussionUnitOfWork(ABC):
    """Interface for the Discussion Unit of Work pattern to manage transactions."""

    discussion_repository: IDiscussionRepository
    message_repository: IMessageRepository
    user_repository: IUserRepository

    @abstractmethod
    def __enter__(self) -> 'IDiscussionUnitOfWork':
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