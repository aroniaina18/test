from abc import ABC, abstractmethod

from ....domain.value_objects import ValidationCode


class IValidationCodeService(ABC):
    """Interface for handling validation code generation and management."""

    @abstractmethod
    def generate_validation_code(self) -> ValidationCode:
        """Generate a secure and unique validation code."""
        pass