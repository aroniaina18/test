from uuid import UUID
from dataclasses import dataclass

from .base import UserBase, ProviderBase
from .collector import Collector
from ..exceptions import SameUserRoleInvitationException
from  ..enums import InvitationStatus

@dataclass
class Invitation:

    id: UUID
    sender: UserBase
    receiver: UserBase
    status: InvitationStatus

    def __post_init__(self):
        if(self.is_provider(self.sender) and self.is_provider(self.receiver)):
            raise SameUserRoleInvitationException()
        
        elif(self.is_collector(self.sender) and self.is_collector(self.receiver)):
            raise SameUserRoleInvitationException()

    @staticmethod
    def is_provider(someone: UserBase) -> bool:
        return isinstance(someone,ProviderBase)
    
    @staticmethod
    def is_collector(someone: UserBase) -> bool:
        return isinstance(someone,Collector)