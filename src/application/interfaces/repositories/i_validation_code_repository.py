from abc import ABC, abstractmethod

from ....domain.value_objects import EmailValidation

class IValidationCodeRepository(ABC):
    @abstractmethod
    def read_last_validation_code(self, email:str) -> EmailValidation | None:
        pass

    @abstractmethod
    def save(self, email:str, code:str) -> EmailValidation:
        pass

    @abstractmethod
    def  set_revoked_last(self, email: str) -> None:
        pass