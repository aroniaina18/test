class InvitationException(Exception):
    """
    Base exception class for all errors related to the invitation process.
    """
    pass

class SameUserRoleInvitationException(InvitationException):
    """
    Exception raised when the sender and the receiver of an invitation 
    have the same role, which is prohibited by business rules.
    """
    def __init__(self, message="Both receiver and sender cannot have the same role") -> None:
        self.message = message
        super().__init__(self.message)