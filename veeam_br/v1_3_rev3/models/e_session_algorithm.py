from enum import StrEnum


class ESessionAlgorithm(StrEnum):
    FULL = "Full"
    INCREMENT = "Increment"
    NONE = "None"

    def __str__(self) -> str:
        return str(self.value)
