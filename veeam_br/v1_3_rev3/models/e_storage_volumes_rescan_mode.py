from enum import StrEnum


class EStorageVolumesRescanMode(StrEnum):
    EVERYTHING = "Everything"
    EXCEPTEXCLUDED = "ExceptExcluded"
    INCLUDEDONLY = "IncludedOnly"

    def __str__(self) -> str:
        return str(self.value)
