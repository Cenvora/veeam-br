from enum import StrEnum


class EStoragePolicyAction(StrEnum):
    CURRENT = "Current"
    DEFAULT = "Default"
    STORED = "Stored"

    def __str__(self) -> str:
        return str(self.value)
