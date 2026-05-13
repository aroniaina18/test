from dataclasses import dataclass
from typing import Union

from ..exceptions import InvalidRatingException

@dataclass(frozen=True)
class Rating:
    """
    Value Object representing a rating between 0 and 5.
    Accepts integers or floats (e.g., 4.5).
    """
    score: Union[int, float]

    def __post_init__(self) -> None:
        """
        Validates the score after initialization.
        """
        if not self.is_valid(self.score):
            raise InvalidRatingException()

    @staticmethod
    def is_valid(value: Union[int, float]) -> bool:
        """
        Checks if the value is within the acceptable range [0, 5].
        """
        try:
            return 0 <= value <= 5
        except TypeError:
            return False

    def __str__(self) -> str:
        return f"{self.score}/5"