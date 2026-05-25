from fastapi import APIRouter, Depends, HTTPException
from uuid import UUID

from src.application.use_cases.invitation.invitation_use_case import InvitationUseCase

from src.application.dtos.invitation.invitation_dto import (
    InvitationCreateInput,
    InvitationOutput,
)

from src.application.dtos.discussion.discussion_dto import DiscussionSummaryOutput

from src.application.exceptions.invitation_exception import (
    InvitationNotFoundException,
    InvitationAlreadyExistsException,
    UnauthorizedInvitationActionException,
)

from src.application.exceptions import UserNotFoundException


router = APIRouter(prefix="/invitations", tags=["Invitations"])

@router.post("", response_model=InvitationOutput)
def send_invitation(
    data: InvitationCreateInput,
    use_case: InvitationUseCase = Depends(),
):
    try:
        return use_case.send_invitation(data)

    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except InvitationAlreadyExistsException as e:
        raise HTTPException(status_code=409, detail=str(e))


@router.post("/{invitation_id}/accept", response_model=DiscussionSummaryOutput)
def accept_invitation(
    invitation_id: UUID,
    user_id: UUID,
    use_case: InvitationUseCase = Depends(),
):
    try:
        return use_case.accept_invitation(invitation_id, user_id)

    except InvitationNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except UnauthorizedInvitationActionException as e:
        raise HTTPException(status_code=403, detail=str(e))


@router.delete("/{invitation_id}/refuse")
def refuse_invitation(
    invitation_id: UUID,
    user_id: UUID,
    use_case: InvitationUseCase = Depends(),
):
    try:
        use_case.refuse_invitation(invitation_id, user_id)
        return {"message": "Invitation refused successfully"}

    except InvitationNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except UnauthorizedInvitationActionException as e:
        raise HTTPException(status_code=403, detail=str(e))


@router.get("/received/{user_id}", response_model=list[InvitationOutput])
def list_received_invitations(
    user_id: UUID,
    use_case: InvitationUseCase = Depends(),
):
    return use_case.list_received_invitations(user_id)