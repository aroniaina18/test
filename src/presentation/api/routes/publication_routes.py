from fastapi import APIRouter, Depends, HTTPException
from uuid import UUID

from src.application.use_cases.publication.publication_use_case import PublishingUseCase
from src.application.dtos.publication.publication_dto import (
    PublicationCreateInput,
    PublicationOutput,
)
from src.application.exceptions.publication_exception import (
    PublicationNotFoundException,
    UnauthorizedActionException,
    PublicationApplicationException,
)
from src.application.exceptions import UserNotFoundException

router = APIRouter(prefix="/publications", tags=["Publications"])


@router.post("", response_model=PublicationOutput)
def create_publication(
    data: PublicationCreateInput,
    use_case: PublishingUseCase = Depends(),
):
    try:
        return use_case.create_post(data)

    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{publication_id}")
def delete_publication(
    publication_id: UUID,
    requesting_user_id: UUID,
    use_case: PublishingUseCase = Depends(),
):
    try:
        use_case.delete_post(publication_id, requesting_user_id)
        return {"message": "Publication deleted successfully"}

    except PublicationNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except UnauthorizedActionException as e:
        raise HTTPException(status_code=403, detail=str(e))


@router.get("/relevant/{user_id}", response_model=list[PublicationOutput])
def list_relevant_publications(
    user_id: UUID,
    use_case: PublishingUseCase = Depends(),
):
    try:
        return use_case.list_relevant_posts(user_id)

    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))