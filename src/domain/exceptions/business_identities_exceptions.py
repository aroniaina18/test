class BusinessIdentityException(Exception):
    """
    Base exception class for all errors related to business identification 
    and legal registration processes in Madagascar.
    """
    pass

class InvalidNifException(BusinessIdentityException):
    """
    Exception raised when a NIF (Numéro d'Identification Fiscale) 
    does not conform to the 10-digit format.
    """
    def __init__(self, message="Invalid NIF format. It must be exactly 10 digits."):
        self.message = message
        super().__init__(self.message)

class InvalidStatException(BusinessIdentityException):
    """
    Exception raised when a STAT (Numéro Statistique) 
    does not conform to the 17-digit format.
    """
    def __init__(self, message="Invalid STAT format. It must be exactly 17 digits."):
        self.message = message
        super().__init__(self.message)

