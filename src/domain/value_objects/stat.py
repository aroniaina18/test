from dataclasses import dataclass


from ..exceptions import  InvalidStatException

@dataclass(frozen=True)
class Stat:
    """
    Value Object representing a Malagasy STAT (Numéro Statistique).
    Standardized to 17 numeric digits.
    """
    value: str

    def __post_init__(self) -> None:
        """
        Normalizes and validates the STAT after instantiation.
        """
        clean_value = self.value.replace(" ", "")

        if not self.is_valid(clean_value):
            raise InvalidStatException()

        object.__setattr__(self, "value", clean_value)

    @staticmethod
    def is_valid(stat_value: str) -> bool:
        """Checks if the STAT string contains exactly 17 digits."""
        return stat_value.isdigit() and len(stat_value) == 17
