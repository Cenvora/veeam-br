from enum import StrEnum


class EGoogleRepositoryStorageClass(StrEnum):
    ARCHIVE = "Archive"
    COLDLINE = "Coldline"
    NEARLINE = "Nearline"
    STANDARD = "Standard"

    def __str__(self) -> str:
        return str(self.value)
