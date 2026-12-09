from enum import Enum


class EGoogleCloudStorageClass(str, Enum):
    COLDLINE = "Coldline"
    NEARLINE = "Nearline"
    STANDARD = "Standard"

    def __str__(self) -> str:
        return str(self.value)
