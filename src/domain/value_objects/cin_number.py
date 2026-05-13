from dataclasses import dataclass

from ..exceptions import InvalidCinException

@dataclass(frozen=True)
class CinNumber:
    """
    Value Object representing a Malagasy National Identity Card (CIN).
    The CIN must consist of exactly 12 numeric digits.
    """
    content: str

    def __post_init__(self) -> None:
        """
        Standardizes and validates the CIN number after initialization.
        """
        clean_content = self.content.replace(" ", "")

        if not self.is_valid(clean_content):
            raise InvalidCinException()

        object.__setattr__(self, "content", clean_content)
    
    @staticmethod
    def is_valid(cin_value: str) -> bool:
        """
        Checks if the provided string matches the Malagasy CIN format.
        A valid CIN must contain exactly 12 digits.
        """
        return cin_value.isdigit() and len(cin_value) == 12

  