from abc import ABC, abstractmethod
from typing import Optional
from uuid import UUID

from ....domain.entities.discussion import Discussion


class IDiscussionRepository(ABC):
    """Interface for the Discussion repository."""

    @abstractmethod
    def add(self, discussion: Discussion) -> None:
        """Add a new discussion to the repository."""
        pass

    @abstractmethod
    def get_by_id(self, discussion_id: UUID) -> Optional[Discussion]:
        """Retrieve a discussion by its unique identifier."""
        pass

    @abstractmethod
    def increment_unread_count(self, discussion_id: UUID, user_id: UUID) -> None:
        """Increment by 1 the unread counter in the junction table for this user."""
        pass

    @abstractmethod
    def reset_unread_count(self, discussion_id: UUID, user_id: UUID) -> None:
        """Reset the unread counter to 0 when the user opens the discussion."""
        pass