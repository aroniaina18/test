class RatingException(Exception):
    """Base exception for evaluation-related errors."""
    pass

class InvalidRatingException(RatingException):
    """Raised when the rating is not between 0 and 5."""
    def __init__(self, message="Rating must be a number between 0 and 5."):
        self.message = message
        super().__init__(self.message)