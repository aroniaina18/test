from pydantic import EmailStr

from ...interfaces import IUserRepository

class ValidateRegistration:
    def __init__(self,email:EmailStr,userRepository: IUserRepository):
        self.email = email
        self.userRepository = userRepository

    def execute(self):
        try:
            self.userRepository.save_user(self.email)
        except Exception :
            raise