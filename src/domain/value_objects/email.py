import re
from dataclasses import dataclass

from ..exceptions import InvalidEmailException

# RFC 5322 compliant regex pattern for email validation
EMAIL_PATTERN = re.compile(
    r"^[a-z0-9!#$%&'*+/=?^_`{|}~-]+"
    r"(?:\.[a-z0-9!#$%&'*+/=?^_`{|}~-]+)*@"
    r"(?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+"
    r"[a-z0-9](?:[a-z0-9-]*[a-z0-9])?$"
)

@dataclass(frozen=True)
class Email:
    """
    Value Object representing a validated email address.
    Ensures consistency by stripping whitespace and converting to lowercase.
    """
    address: str

    def __post_init__(self) -> None:
        """
        Performs automatic validation and normalization during instantiation.
        Standardizes the address by trimming whitespace and forcing lowercase.
        """
        clean_address = self.address.strip().lower()
        
        object.__setattr__(self, "address", clean_address)

        if not self._is_valid(clean_address):
            raise InvalidEmailException()

    @staticmethod
    def _is_valid(address: str) -> bool:
        """
        Validates the email format using a regular expression.
        """
        return bool(EMAIL_PATTERN.match(address))

    def __str__(self) -> str:
        """
        Returns the string representation of the email address.
        """
        return self.address