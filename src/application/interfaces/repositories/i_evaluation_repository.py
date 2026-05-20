from abc import ABC, abstractmethod
from typing import List, Optional
from uuid import UUID

from ....domain.entities import Evaluation


class IEvaluationRepository(ABC):
    """Interface for the Evaluation repository."""

    @abstractmethod
    def add(self, evaluation: Evaluation) -> None:
        """Add a new evaluation to the repository."""
        pass

    @abstractmethod
    def get_by_id(self, evaluation_id: UUID) -> Optional[Evaluation]:
        """Retrieve an evaluation by its unique identifier."""
        pass

    @abstractmethod
    def update(self, evaluation: Evaluation) -> None:
        """Update an existing evaluation's data."""
        pass

    @abstractmethod
    def delete(self, evaluation_id: UUID) -> None:
        """Delete an evaluation from the repository by its id."""
        pass

    @abstractmethod
    def get_all_by_assessee(self, assessee_id: UUID) -> List[Evaluation]:
        """Retrieve all evaluations received by a specific user (the assessee)."""
        pass

    @abstractmethod
    def get_top_evaluations_by_assessee(self, assessee_id: UUID, limit: int = 5) -> List[Evaluation]:
        """Retrieve the best evaluations for a user, sorted by score in descending order."""
        pass

    @abstractmethod
    def get_bottom_evaluations_by_assessee(self, assessee_id: UUID, limit: int = 5) -> List[Evaluation]:
        """Retrieve the worst evaluations for a user, sorted by score in ascending order."""
        pass