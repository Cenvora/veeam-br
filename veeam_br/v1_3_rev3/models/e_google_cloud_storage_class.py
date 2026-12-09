from enum import StrEnum


class EGoogleCloudStorageClass(StrEnum):
    COLDLINE = "Coldline"
    NEARLINE = "Nearline"
    STANDARD = "Standard"

    def __str__(self) -> str:
        return str(self.value)
