class PhoneNumberException(Exception):
    """
    Base exception class for all errors related to the phone number validation process.
    """
    pass

class InvalidPhoneNumberException(PhoneNumberException):
    """
    Exception raised when a phone number does not conform to 
    the expected format or fails country-specific validation rules.
    """
    def __init__(self, message="Invalid phone number format") -> None:
        self.message = message
        super().__init__(self.message)