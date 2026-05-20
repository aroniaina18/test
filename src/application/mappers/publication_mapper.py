from typing import Union

from ...domain.entities import CollectorPublication, ProviderPublication
from ..dtos import PublicationOutput

PublicationEntity = Union[ProviderPublication, CollectorPublication]


class PostMapper:
    """Utility class to map Publication domain entities to Data Transfer Objects (DTOs)."""

    @staticmethod
    def to_output(entity: PublicationEntity) -> PublicationOutput:
        """Transform a publication entity (Provider or Collector) into a single unified DTO."""
        return PublicationOutput(
            id=entity.id,
            sender_id=entity.sender.id,
            sender_name=getattr(entity.sender, 'name', str(entity.sender.id)),
            description=entity.description,
            category=entity.category,
            localisation=entity.localisation,
            quantity=entity.quantity,
            photo=getattr(entity, 'photo', None)
        )