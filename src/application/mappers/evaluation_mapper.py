from ...domain.entities.evaluation import Evaluation
from ..dtos.evaluation.evaluation_dto import EvaluationOutput


class EvaluationMapper:
    """Utility class to map Evaluation domain entities to Data Transfer Objects (DTOs)."""

    @staticmethod
    def to_output(evaluation: Evaluation, assessee_score: float | None) -> EvaluationOutput:
        """Convert an Evaluation domain entity into an EvaluationOutput DTO."""
        return EvaluationOutput(
            id=evaluation.id,
            assessor_id=evaluation.assessor.id,
            assessee_id=evaluation.assessee.id,
            rating_value=evaluation.rating.score, 
            review=evaluation.review,
            current_assessee_score=assessee_score
        )