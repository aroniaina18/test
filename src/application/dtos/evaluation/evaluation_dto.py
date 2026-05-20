from dataclasses import dataclass
from uuid import UUID
from typing import Optional

@dataclass
class EvaluationCreateInput:
    assessor_id: UUID
    assessee_id: UUID
    rating_value: float
    review: str

@dataclass
class EvaluationUpdateInput:
    evaluation_id: UUID
    assessor_id: UUID  
    new_rating_value: float
    new_review: str

@dataclass
class EvaluationOutput:
    id: UUID
    assessor_id: UUID
    assessee_id: UUID
    rating_value: float
    review: str
    current_assessee_score: Optional[float] 