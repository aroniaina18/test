import uuid
from typing import List


from ....domain.entities.provider_publication import ProviderPublication
from ....domain.entities.collector_publication import CollectorPublication
from ....domain.entities.base.provider_base import ProviderBase
from ....domain.entities.collector import Collector as CollectorUser
from ...dtos import PublicationCreateInput, PublicationOutput
from ...interfaces.i_publication_uow import IPublicationUnitOfWork
from ...mappers import PostMapper
from ...exceptions import (
    PublicationNotFoundException, 
    UnauthorizedActionException,
    UserNotFoundException,
)

class PublishingUseCase:
    def __init__(self, uow: IPublicationUnitOfWork):
        self.uow = uow

    def create_post(self, data: PublicationCreateInput) -> PublicationOutput:
        with self.uow:
            sender = self.uow.user_repository.get_by_id(data.sender_id)
            if not sender:
                raise UserNotFoundException()

            publication_id = uuid.uuid4()
            
            if isinstance(sender, ProviderBase):
                publication = ProviderPublication(
                    id=publication_id,
                    sender=sender,
                    description=data.description,
                    category=data.category,
                    localisation=data.localisation,
                    quantity=data.quantity,
                    photo=data.photo
                )
            else:
                publication = CollectorPublication(
                    id=publication_id,
                    sender=sender,
                    description=data.description,
                    category=data.category,
                    localisation=data.localisation,
                    quantity=data.quantity
                )

            self.uow.publication_repository.add(publication)
            self.uow.commit()

            return PostMapper.to_output(publication)

    def delete_post(self, publication_id: uuid.UUID, requesting_user_id: uuid.UUID) -> None:
        with self.uow:
            publication = self.uow.publication_repository.get_by_id(publication_id)
            if not publication:
                raise PublicationNotFoundException(str(publication_id))

            if publication.sender.id != requesting_user_id:
                raise UnauthorizedActionException()

            self.uow.publication_repository.delete(publication_id)
            self.uow.commit()

    def list_relevant_posts(self, user_id: uuid.UUID) -> List[PublicationOutput]:
        """Logique : Collector voit les ProviderPosts, Provider voit les CollectorPosts"""
        with self.uow:
            user = self.uow.user_repository.get_by_id(user_id)
            if not user:
                raise UserNotFoundException(str(user_id))

            if isinstance(user, CollectorUser):
                posts = self.uow.publication_repository.get_all_provider_publications()
            elif isinstance(user, ProviderBase):
                posts = self.uow.publication_repository.get_all_collector_publications()
            else:
                posts = []

            # Mapping de chaque entité vers le DTO de sortie
            return [PostMapper.to_output(p) for p in posts]