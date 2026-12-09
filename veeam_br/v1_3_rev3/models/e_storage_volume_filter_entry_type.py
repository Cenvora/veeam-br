from enum import Enum


class EStorageVolumeFilterEntryType(str, Enum):
    VOLUME = "Volume"
    WILDCARD = "Wildcard"

    def __str__(self) -> str:
        return str(self.value)
