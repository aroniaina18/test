from abc import ABC, abstractmethod

from .repositories.i_evaluation_repository import IEvaluationRepository
from .repositories.i_user_repository import IUserRepository


class IEvaluationUnitOfWork(ABC):
    """Interface for the Evaluation Unit of Work pattern to manage transactions."""

    evaluation_repository: IEvaluationRepository
    user_repository: IUserRepository

    @abstractmethod
    def __enter__(self) -> 'IEvaluationUnitOfWork':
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