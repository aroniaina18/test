class UserAuhenticationException(Exception):
    pass

class UserNotFoundException(UserAuhenticationException):
    def __init__(self):
        super().__init__("User not found")

class InvalidPasswordException(UserAuhenticationException):
    def __init__(self):
        super().__init__("Invalid password")