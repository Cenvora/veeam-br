from enum import Enum


class EAzureArchiveAccessTier(str, Enum):
    ARCHIVE = "Archive"
    COLD = "Cold"

    def __str__(self) -> str:
        return str(self.value)
