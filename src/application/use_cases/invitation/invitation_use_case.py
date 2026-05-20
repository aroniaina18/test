import uuid
from typing import List


from ....domain.entities import Invitation,Discussion
from ....domain.enums import InvitationStatus
from ...dtos import InvitationCreateInput,InvitationOutput,DiscussionSummaryOutput
from ...interfaces import IInvitationUnitOfWork
from ...mappers import InvitationMapper
from ...exceptions import (
    InvitationNotFoundException,
    InvitationAlreadyExistsException,
    UnauthorizedInvitationActionException,
    UserNotFoundException
)

class InvitationUseCase:
    def __init__(self, uow: IInvitationUnitOfWork):
        self.uow = uow

    def send_invitation(self, data: InvitationCreateInput) -> InvitationOutput:
        with self.uow:
            sender = self.uow.user_repository.get_by_id(data.sender_id)
            receiver = self.uow.user_repository.get_by_id(data.receiver_id)

            if not sender or not receiver:
                raise UserNotFoundException("Utilisateur introuvable.")

            if self.uow.invitation_repository.exists_pending_between(data.sender_id, data.receiver_id):
                raise InvitationAlreadyExistsException()

            invitation = Invitation(
                id=uuid.uuid4(),
                sender=sender,
                receiver=receiver,
                status=InvitationStatus.PENDING
            )

            self.uow.invitation_repository.add(invitation)
            self.uow.commit()
            return InvitationMapper.to_invitation_output(invitation)

    def accept_invitation(self, invitation_id: uuid.UUID, user_id: uuid.UUID) -> DiscussionSummaryOutput:
        with self.uow:
            invitation = self.uow.invitation_repository.get_by_id(invitation_id)
            if not invitation:
                raise InvitationNotFoundException(str(invitation_id))

            if invitation.receiver.id != user_id:
                raise UnauthorizedInvitationActionException()

            invitation.status = InvitationStatus.ACCEPTED
            self.uow.invitation_repository.update(invitation)

            discussion = Discussion(
                id=uuid.uuid4(),
                user_id=[invitation.sender.id, invitation.receiver.id]
            )
            self.uow.discussion_repository.add(discussion)

            self.uow.commit()
            return InvitationMapper.to_discussion_output(discussion)

    def refuse_invitation(self, invitation_id: uuid.UUID, user_id: uuid.UUID) -> None:
        """Supprime l'invitation pour permettre une réinitialisation"""
        with self.uow:
            invitation = self.uow.invitation_repository.get_by_id(invitation_id)
            if not invitation:
                raise InvitationNotFoundException(str(invitation_id))

            if invitation.receiver.id != user_id:
                raise UnauthorizedInvitationActionException()

            self.uow.invitation_repository.delete(invitation_id)
            self.uow.commit()

    def list_received_invitations(self, user_id: uuid.UUID) -> List[InvitationOutput]:
        with self.uow:
            invitations = self.uow.invitation_repository.get_pending_by_receiver(user_id)
            return [InvitationMapper.to_invitation_output(i) for i in invitations]