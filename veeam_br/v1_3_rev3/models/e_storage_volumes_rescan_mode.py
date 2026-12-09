from enum import Enum


class EStorageVolumesRescanMode(str, Enum):
    EVERYTHING = "Everything"
    EXCEPTEXCLUDED = "ExceptExcluded"
    INCLUDEDONLY = "IncludedOnly"

    def __str__(self) -> str:
        return str(self.value)
