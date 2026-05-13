from dataclasses import dataclass
from uuid import UUID
from datetime import datetime

@dataclass
class Message:

    id : UUID
    id_discussion: UUID
    sender_id : UUID
    content: str  
    dt_created: datetime 