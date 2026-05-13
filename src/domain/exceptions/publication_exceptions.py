class PublicationException(Exception):
    pass

class AccessDeniedException(PublicationException):
    def __init__(self, message="The user type is not allowed to create this type of publication.")-> None:
        self.message = message
        super().__init__(message)