from ...dtos import UserLoginDTO
from ...exceptions import EmailAlreadyuserException
from ...interfaces import IUserRepository, ITokenRepository

class UserLogin:
    def __init__(self,data: UserLoginDTO, userRepository : IUserRepository, tokenRepository : ITokenRepository):
        self.data = data
        self.userRepository = userRepository
        self.tokenRepository = tokenRepository

    def execute(self):
        try:
            user = self.userRepository.read_user_by_email(self.data.email)
        except Exception : 
            raise 