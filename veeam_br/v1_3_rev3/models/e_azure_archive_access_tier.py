from enum import StrEnum


class EAzureArchiveAccessTier(StrEnum):
    ARCHIVE = "Archive"
    COLD = "Cold"

    def __str__(self) -> str:
        return str(self.value)
