from enum import Enum


class EGoogleRepositoryStorageClass(str, Enum):
    ARCHIVE = "Archive"
    COLDLINE = "Coldline"
    NEARLINE = "Nearline"
    STANDARD = "Standard"

    def __str__(self) -> str:
        return str(self.value)
