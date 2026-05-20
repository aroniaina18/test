class PublicationApplicationException(Exception):
    pass

class PublicationNotFoundException(PublicationApplicationException):
    def __init__(self, str):
        super().__init__(f"Publication  not found .")


class UnauthorizedActionException(PublicationApplicationException):
    def __init__(self):
        super().__init__("User is not authorized to perform this action.")