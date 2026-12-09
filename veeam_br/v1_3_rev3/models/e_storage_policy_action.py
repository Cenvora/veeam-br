from enum import Enum


class EStoragePolicyAction(str, Enum):
    CURRENT = "Current"
    DEFAULT = "Default"
    STORED = "Stored"

    def __str__(self) -> str:
        return str(self.value)
