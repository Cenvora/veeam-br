from enum import StrEnum


class EDiskCreationMode(StrEnum):
    SOURCE = "Source"
    THICK = "Thick"
    THICKEAGERZEROED = "ThickEagerZeroed"
    THIN = "Thin"

    def __str__(self) -> str:
        return str(self.value)
