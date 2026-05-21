class AuthenticationException(Exception):
    """Base exception for all authentication-related issues."""
    


class InvalidTokenException(AuthenticationException):
    """Raised when the provided token is not found in the system."""
    def __init__(self, message="Token Not Found"):
        super().__init__(message)



class ExpiredTokenException(AuthenticationException):
    """Raised when a valid token is used after its expiration date."""
    def __init__(self, message="Invalid  Expired"):
        super().__init__(message)


class RevokedTokenException(AuthenticationException):
    def __init__(self, message="Revoked Token"):
        super().__init__(message)