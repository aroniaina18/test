from dataclasses import dataclass
from uuid import UUID
from datetime import datetime

@dataclass
class MessageCreateInput:
    discussion_id: UUID
    sender_id: UUID
    content: str

@dataclass
class MessageOutput:
    id: UUID
    discussion_id: UUID
    sender_id: UUID
    content: str
    created_at: datetime