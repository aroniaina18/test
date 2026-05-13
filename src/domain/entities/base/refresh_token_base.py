from abc import ABC
from uuid import UUID
from dataclasses import dataclass




@dataclass(frozen=True)
class RefreshTokenBase(ABC):

    id: UUID
    id_user: str
    family_id: str
    hashed_token: str
    dt_created: str
    duration_day: int 
     

