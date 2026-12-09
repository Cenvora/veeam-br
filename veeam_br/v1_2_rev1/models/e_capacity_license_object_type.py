from enum import StrEnum


class ECapacityLicenseObjectType(StrEnum):
    FILESHARE = "FileShare"
    OBJECTSTORAGE = "ObjectStorage"

    def __str__(self) -> str:
        return str(self.value)
