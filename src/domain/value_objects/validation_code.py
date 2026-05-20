from dataclasses import dataclass

@dataclass(frozen=True)
class ValidationCode:
    code: str

    def __post_init__(self):
        """
        Executes automatically right after object creation 
        to validate domain data rules.
        """
        if len(self.code) != 6 or not self.code.isdigit():
            raise ValueError("The validation code must be a string composed of exactly 6 digits.")