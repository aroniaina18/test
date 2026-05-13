from dataclasses import dataclass
from ..exceptions import InvalidNifException

@dataclass(frozen=True)
class Nif:
    """
    Value Object representing a Malagasy NIF (Numéro d'Identification Fiscale).
    Standardized to 10 numeric digits.
    """
    value: str

    def __post_init__(self) -> None:
        """
        Normalizes and validates the NIF after instantiation.
        """
        clean_value = self.value.replace(" ", "")

        if not self.is_valid(clean_value):
            raise InvalidNifException()

        object.__setattr__(self, "value", clean_value)

    @staticmethod
    def is_valid(nif_value: str) -> bool:
        """Checks if the NIF string contains exactly 10 digits."""
        return nif_value.isdigit() and len(nif_value) == 10

