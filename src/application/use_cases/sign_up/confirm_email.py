from ...dtos import EmailValidationDTO
from ...interfaces import IUserUOW
from ...exceptions import (
    ValidationCodeExpiredException,
    InvalidValidationCodeException,
    RevokedValidationCodeException
)

class ConfirmEmailUseCase:
    def __init__(
            self,
            user_uow: IUserUOW
            ) -> None:
        self.user_uow = user_uow


    def execute(self,email_validation_dto: EmailValidationDTO) -> None:

        last_email_validation = self.user_uow.validation_code_repository.read_last_validation_code(
        email=email_validation_dto.email
        )
        
        if last_email_validation.is_revoked():
            raise RevokedValidationCodeException()
        
        if last_email_validation.is_expired():
            raise ValidationCodeExpiredException()
        
        if not last_email_validation.matches(email_validation_dto.code):
            raise InvalidValidationCodeException() 

        with self.user_uow as uow:
            uow.user_repository.save_user_by_email(email_validation_dto.email)
            uow.commit()