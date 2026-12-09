from enum import StrEnum


class ECredentialsType(StrEnum):
    LINUX = "Linux"
    STANDARD = "Standard"

    def __str__(self) -> str:
        return str(self.value)
