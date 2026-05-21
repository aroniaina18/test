from abc import ABC, abstractmethod
from uuid import UUID,uuid4

from ...dtos import RefreshTokenOutput

class ITokenRepository(ABC):
    @abstractmethod
    def save(self, id_user:UUID,family_id:UUID,id:UUID=uuid4()) -> str:
        pass

    @abstractmethod
    def get_by_id(self,id) -> RefreshTokenOutput :
        pass

    @abstractmethod
    def revok_all_family(self,family_id) -> None:
        pass

    @abstractmethod
    def set_revoked_by_id(sef,id)->None:
        pass
