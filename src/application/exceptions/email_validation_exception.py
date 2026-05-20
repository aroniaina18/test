class EmailValidationException(Exception):
    pass

class ValidationCodeExpiredException(EmailValidationException):
    def __init__(self, message: str = "Validation code is expired") -> None:
        super().__init__(message)

class InvalidValidationCodeException(EmailValidationException):
    def __init__(self, message: str = "Invalid validation code") -> None:
        super().__init__(message)

class RevokedValidationCodeException(EmailValidationException):
    def __init__(self, message: str = "Validation code has been revoked") -> None:
        super().__init__(message)