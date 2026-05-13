class EvaluationException(Exception):
    """
    Base exception class for all errors related to the invitation process.
    """
    pass

class SameUserRoleEvaluationException(EvaluationException):
    """
    Exception raised when the assessor and the assessee of an invitation 
    have the same role, which is prohibited by business rules.
    """
    def __init__(self, message="Both assessor and assessee cannot have the same role") -> None:
        self.message = message
        super().__init__(self.message)