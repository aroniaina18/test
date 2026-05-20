from abc import ABC, abstractmethod
from uuid import UUID


class IConnectionTracker(ABC):
    """Interface to track active user connections across discussions."""

    @abstractmethod
    def is_user_in_discussion(self, user_id: UUID, discussion_id: UUID) -> bool:
        """Check if the user is currently connected to this specific discussion."""
        pass