from ...interfaces import (
    IMailService,
    IValidationCodeService,
    IUserUOW
)

class SendMailValidation: 
    def __init__(
        self,
        email_service: IMailService,
        user_uow: IUserUOW,
        validation_code_service: IValidationCodeService
    ) -> None:
        self.email_service = email_service
        self.user_uow = user_uow
        self.validation_code_service = validation_code_service

    def execute(self, email: str) -> None:

        validation_code = self.validation_code_service.generate_validation_code(email)
        
        with self.user_uow as uow:
            uow.validation_code_repository.set_revoked_last(email)
            uow.validation_code_repository.save(email=email, code=validation_code)
            uow.commit()

        self.email_service.send_validation_code(email=email, code=validation_code)
        
