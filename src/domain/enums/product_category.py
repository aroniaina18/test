from enum import Enum


class ProductCategory(Enum):
    ANIMAL = "animalière"
    VEGETAL = "végétale"
    CEREAL = "céréale"

    def __str__(self) -> str:
        return self.value
