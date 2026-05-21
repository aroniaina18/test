from uuid import uuid4

from ...dtos import UserLoginDTO, TokenOutput
from ...exceptions import UserNotFoundException, InvalidPasswordException
from ...interfaces import IUserUOW,ITokenService
from ...services import IPasswordHasher


class UserLogin:
    def __init__(
        self,
        user_uow : IUserUOW,
        passwordHasher : IPasswordHasher,
        tokenService : ITokenService) -> None:

        self.user_uow = user_uow
        self.passwordHasher = passwordHasher
        self.tokenService = tokenService

    def execute(self, data: UserLoginDTO) -> TokenOutput:

        user = self.user_uow.user_repository.read_user_by_email(data.email)

        if not user:
            raise UserNotFoundException()
        
        if not  self.passwordHasher.verify_password(password=data.password, hashed_password=user.password):
            raise InvalidPasswordException()
        
        token = self.tokenService.generate_token(user)

        with self.user_uow as uow:
            id = uuid4()
            uow.token_repository.save(id_user=user.id,family_id=uuid4(),id=id)
            uow.commit()

            token_response = TokenOutput(
                refresh_token= id,
                access_token= token
            )

        return token_response
            
            
