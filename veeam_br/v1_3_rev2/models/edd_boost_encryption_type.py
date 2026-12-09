from enum import StrEnum


class EDDBoostEncryptionType(StrEnum):
    HIGH = "High"
    MEDIUM = "Medium"

    def __str__(self) -> str:
        return str(self.value)
