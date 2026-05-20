from datetime import datetime

from ...domain.entities import Message
from ..dtos.discussion.message_dto import MessageOutput


class MessageMapper:
    """Utility class to map Message domain entities to Data Transfer Objects (DTOs)."""

    @staticmethod
    def to_output(entity: Message) -> MessageOutput:
        """Convert a Message domain entity into a MessageOutput DTO."""
        return MessageOutput(
            id=entity.id,
            discussion_id=entity.id_discussion,
            sender_id=entity.sender_id,
            content=entity.content,
            created_at=getattr(entity, 'created_at', datetime.now())
        )