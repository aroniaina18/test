from abc import ABC, abstractmethod


from ....domain.value_objects import Email

class IValidationCodeRepository(ABC):
    @abstractmethod
    def validate_validation_code(self, email: Email, code: str) -> None:
        pass

    @abstractmethod
    def save_validation_code(self, email: Email) -> str:
        pass