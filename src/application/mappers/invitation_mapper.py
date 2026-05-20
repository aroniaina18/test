from ...domain.entities.discussion import Discussion
from ...domain.entities.invitation import Invitation
from ..dtos.discussion.discussion_dto import DiscussionOutput
from ..dtos.invitation.invitation_dto import InvitationOutput


class InvitationMapper:
    """Utility class to map Invitation and related entities to Data Transfer Objects (DTOs)."""

    @staticmethod
    def to_invitation_output(entity: Invitation) -> InvitationOutput:
        """Convert an Invitation domain entity into an InvitationOutput DTO."""
        return InvitationOutput(
            id=entity.id,
            sender_id=entity.sender.id,
            receiver_id=entity.receiver.id,
            status=entity.status.value
        )

    @staticmethod
    def to_discussion_output(entity: Discussion) -> DiscussionOutput:
        """Convert a Discussion domain entity into a DiscussionOutput DTO."""
        return DiscussionOutput(
            id=entity.id,
            user_ids=entity.user_id
        )