from dataclasses import dataclass
from uuid import UUID


@dataclass
class Discussion:

    id : UUID
    user_id : list[UUID]
     
    