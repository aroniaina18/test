from pydantic import EmailStr

from ...interfaces import IMailService, IValidationCodeRepository


class EmailResendValidationCode:
    def __init__(
        self, 
        email : EmailStr, 
        email_service: IMailService,
        validation_code_repository: IValidationCodeRepository) -> None:

        self.email = email
        self.email_service = email_service
        self.validation_code_repository = validation_code_repository

    def execute(self) -> None:
        try:
            code = self.validation_code_repository.save_validation_code(self.email)
            self.email_service.send_email_validation(self.email, code)

        except Exception :
            raise