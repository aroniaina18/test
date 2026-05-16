class SignInException(Exception):
    pass

class EmailAlreadyuserException(SignInException):
    def __init__(self,message = "The email is already used by another account")-> None:
        self.message  = message
        super().__init__(self.message)