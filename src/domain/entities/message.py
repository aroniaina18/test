from dataclasses import dataclass
from uuid import UUID

@dataclass
class Message:

    id : UUID
    id_discussion: UUID
    sender_id : UUID
    content: str  