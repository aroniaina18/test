from abc import ABC, abstractmethod
from uuid import UUID
from typing import Optional, List,Union


from ....domain.entities import ProviderPublication,CollectorPublication

class IPublicationRepository(ABC):
    @abstractmethod
    def add(self, publication: Union[ProviderPublication, CollectorPublication]) -> None:
        pass

    @abstractmethod
    def get_by_id(self, publication_id: UUID) -> Optional[Union[ProviderPublication, CollectorPublication]]:
        pass

    @abstractmethod
    def delete(self, publication_id: UUID) -> None:
        pass

    @abstractmethod
    def get_all_provider_publications(self) -> List[ProviderPublication]:
        pass

    @abstractmethod
    def get_all_collector_publications(self) -> List[CollectorPublication]:
        pass