from abc import ABC, abstractmethod
from uuid import UUID
from typing import Optional, List

from ....domain.entities.invitation import Invitation

class IInvitationRepository(ABC):
    @abstractmethod
    def add(self, invitation: Invitation) -> None:
        pass

    @abstractmethod
    def get_by_id(self, invitation_id: UUID) -> Optional[Invitation]:
        pass

    @abstractmethod
    def get_pending_by_receiver(self, receiver_id: UUID) -> List[Invitation]:
        pass

    @abstractmethod
    def delete(self, invitation_id: UUID) -> None:
        pass

    @abstractmethod
    def update(self, invitation: Invitation) -> None:
        pass

    @abstractmethod
    def exists_pending_between(self, sender_id: UUID, receiver_id: UUID) -> bool:
        pass