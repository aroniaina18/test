from dataclasses import dataclass
from uuid import UUID
from typing import Optional

@dataclass
class DiscussionSummaryOutput:
    id: UUID
    interlocutor_name: str
    last_message: Optional[str]
    unread_count: int