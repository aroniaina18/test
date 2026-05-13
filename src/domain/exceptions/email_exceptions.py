class EmailException(Exception):
    """
    Base exception class for all errors related to the email .
    """
    pass

class InvalidEmailException(EmailException):
    """
    Exception raised when an email address does not conform to 
    the required format or validation rules.
    """
    def __init__(self, message="Invalid email format") -> None:
        self.message = message
        super().__init__(self.message)