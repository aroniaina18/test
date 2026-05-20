from abc import ABC, abstractmethod


class IMailService(ABC):
    """Interface for handling email services."""

    @abstractmethod
    def send_email_validation(self, email: str, code: str) -> None:
        """Send a validation code to the user's email address."""
        pass