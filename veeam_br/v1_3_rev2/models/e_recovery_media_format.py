from enum import StrEnum


class ERecoveryMediaFormat(StrEnum):
    ISO = "Iso"

    def __str__(self) -> str:
        return str(self.value)
