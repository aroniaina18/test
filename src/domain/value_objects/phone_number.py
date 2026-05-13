import re
from dataclasses import dataclass
from typing import Union

from ..exceptions import InvalidPhoneNumberException

# Pattern for Madagascar mobile operators: 032 (Orange), 033 (Airtel), 034 (Telma)
MALAGASY_PHONE_NUMBER_PATTERN = re.compile(r"^03[234]\d{7}$")


@dataclass(frozen=True)
class MalagasyPhoneNumber:
    """
    Value Object representing a Malagasy phone number.
    Ensures the phone number is correctly formatted and belongs to a local operator.
    """
    value: Union[str, int]

    def __post_init__(self) -> None:
        """
        Handles conversion from integer to string and performs formatting and validation.
        Standardizes the number by removing non-digits and ensuring the '0' prefix.
        """
        raw_value = str(self.value).strip()

        clean_value = re.sub(r"\D", "", raw_value)

        if len(clean_value) == 9 and clean_value[0] in "234":
            clean_value = "0" + clean_value

        object.__setattr__(self, "value", clean_value)

        if not self._is_valid(clean_value):
            raise InvalidPhoneNumberException()

    @staticmethod
    def _is_valid(phone: str) -> bool:
        """
        Checks if the phone number matches the official Malagasy mobile pattern.
        """
        return bool(MALAGASY_PHONE_NUMBER_PATTERN.match(phone))

    def __str__(self) -> str:
        """
        Returns the string representation of the phone number.
        """
        return self.value