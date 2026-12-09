from enum import StrEnum


class ETaskSessionAlgorithm(StrEnum):
    FULL = "Full"
    INCREMENT = "Increment"
    NONE = "None"
    SYNTHETIC = "Synthetic"

    def __str__(self) -> str:
        return str(self.value)
