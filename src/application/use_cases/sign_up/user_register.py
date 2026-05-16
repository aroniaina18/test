from typing import TypeVar

from ...exceptions import EmailAlreadyuserException
from ....domain.entities.base import UserBase
from ...services import IPasswordHasher
from ...interfaces import (
    IMailService,
    IRegistrationRepository,
    UserMapper,
    IUserRepository,
    IValidationCodeRepository
)


UserDTO = TypeVar("UserDTO")
UserEntity = TypeVar("UserEntity", bound=UserBase)


class UserRegister:
    def __init__(
        self,
        data: UserDTO,
        email_service: IMailService,
        registration_repository: IRegistrationRepository,
        user_repository: IUserRepository,
        mapper: UserMapper[UserDTO, UserEntity],
        password_hasher: IPasswordHasher,
        validation_code_repository: IValidationCodeRepository,
    ) -> None:
        
        self.data = data
        self.email_service = email_service
        self.registration_repository = registration_repository
        self.user_repository = user_repository
        self.mapper = mapper
        self.password_hasher = password_hasher
        self.validation_code_repository = validation_code_repository

    def execute(self) -> None:
        if self.user_repository.read_user_by_email(self.data.email):
            raise EmailAlreadyuserException()

        try:
            self.registration_repository.delete_registration_duplication(self.data.email)
            self.data = self.mapper.from_dto_to_entity(self.data)
            self.data.password = self.password_hasher.hash_password(self.data.password)
            self.registration_repository.save_registration(self.data.email)
            code = self.validation_code_repository.save_validation_code(self.data.email)
            self.email_service.send_email_validation(self.data.email, code)

        except Exception :
            raise
