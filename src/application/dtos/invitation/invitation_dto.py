from dataclasses import dataclass
from uuid import UUID

@dataclass
class InvitationCreateInput:
    sender_id: UUID
    receiver_id: UUID

@dataclass
class InvitationOutput:
    id: UUID
    sender_id: UUID
    receiver_id: UUID
    status: str