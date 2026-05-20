from abc import ABC, abstractmethod
from uuid import UUID

from ...dtos.discussion.message_dto import MessageOutput


class IRealtimePublisher(ABC):
    """Interface for publishing real-time updates and messages."""

    @abstractmethod
    def publish_message(self, discussion_id: UUID, message: MessageOutput) -> None:
        """Send the message via WebSocket."""
        pass

    @abstractmethod
    def publish_notification(self, user_id: UUID, content: str) -> None:
        """Send a push or system notification."""
        pass