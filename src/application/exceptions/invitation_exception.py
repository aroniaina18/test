class InvitationApplicationException(Exception):
    """Base exception for all invitation application errors."""
    pass

class InvitationNotFoundException(InvitationApplicationException):
    """Exception raised when a requested invitation cannot be found."""
    def __init__(self, invitation_id: str):
        super().__init__(f"Invitation {invitation_id} does not exist.")

class InvitationAlreadyExistsException(InvitationApplicationException):
    """Exception raised when an invitation is already pending between two users."""
    def __init__(self):
        super().__init__("An invitation is already in progress between these two users.")

class UnauthorizedInvitationActionException(InvitationApplicationException):
    """Exception raised when a user does not have permission to modify or act on an invitation."""
    def __init__(self):
        super().__init__("You do not have permission to act on this invitation.")