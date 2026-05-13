class CinException(Exception):
    """
        Base exception class for all errors related to the cin.
    """
    pass

class InvalidCinException(CinException):
    """Raised when the CIN number does not match the 12-digit format."""
    def __init__(self, message="Invalid CIN format. It must be exactly 12 digits.") -> None:
        super().__init__(message)