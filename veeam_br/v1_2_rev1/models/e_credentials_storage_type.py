from enum import StrEnum


class ECredentialsStorageType(StrEnum):
    PERMANENT = "Permanent"
    SINGLEUSE = "SingleUse"

    def __str__(self) -> str:
        return str(self.value)
