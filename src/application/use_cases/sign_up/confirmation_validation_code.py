from pydantic import EmailStr

from ...interfaces import IValidationCodeRepository

class ConfirmationValidationCode:
    def __init__(self, email: EmailStr,code:str, validation_code_repository: IValidationCodeRepository) -> None:
        self.code = code
        self.email = email
        self.validation_code_repository = validation_code_repository

    def execute(self) -> None:
        try :
            self.validation_code_repository.validate_validation_code(self.email, self.code)
        except Exception :
            raise