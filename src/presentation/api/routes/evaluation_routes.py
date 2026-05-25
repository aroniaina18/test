from fastapi import APIRouter, Depends, HTTPException
from uuid import UUID

from src.application.use_cases.evaluation.evaluation_use_case import EvaluationUseCase

from src.application.dtos.evaluation.evaluation_dto import (
    EvaluationCreateInput,
    EvaluationUpdateInput,
    EvaluationOutput,
)

from src.application.exceptions.evaluation_exception import (
    EvaluationNotFoundException,
    UnauthorizedEvaluationActionException,
)

from src.application.exceptions import UserNotFoundException


router = APIRouter(prefix="/evaluations", tags=["Evaluations"])


@router.post("", response_model=EvaluationOutput)
def add_evaluation(
    data: EvaluationCreateInput,
    use_case: EvaluationUseCase = Depends(),
):
    try:
        return use_case.add_evaluation(data)

    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.put("", response_model=EvaluationOutput)
def update_evaluation(
    data: EvaluationUpdateInput,
    use_case: EvaluationUseCase = Depends(),
):
    try:
        return use_case.update_evaluation(data)

    except EvaluationNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except UnauthorizedEvaluationActionException as e:
        raise HTTPException(status_code=403, detail=str(e))


@router.delete("/{evaluation_id}")
def delete_evaluation(
    evaluation_id: UUID,
    assessor_id: UUID,
    use_case: EvaluationUseCase = Depends(),
):
    try:
        use_case.delete_evaluation(evaluation_id, assessor_id)
        return {"message": "Evaluation deleted successfully"}

    except EvaluationNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))

    except UnauthorizedEvaluationActionException as e:
        raise HTTPException(status_code=403, detail=str(e))


@router.get("/received/{user_id}", response_model=list[EvaluationOutput])
def get_all_received_evaluations(
    user_id: UUID,
    use_case: EvaluationUseCase = Depends(),
):
    try:
        return use_case.get_all_received_evaluations(user_id)

    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/top/{user_id}", response_model=list[EvaluationOutput])
def get_top_5_evaluations(
    user_id: UUID,
    use_case: EvaluationUseCase = Depends(),
):
    try:
        return use_case.get_top_5_evaluations(user_id)

    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.get("/bottom/{user_id}", response_model=list[EvaluationOutput])
def get_bottom_5_evaluations(
    user_id: UUID,
    use_case: EvaluationUseCase = Depends(),
):
    try:
        return use_case.get_bottom_5_evaluations(user_id)

    except UserNotFoundException as e:
        raise HTTPException(status_code=404, detail=str(e))