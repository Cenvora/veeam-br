from enum import StrEnum


class EStorageVolumeFilterEntryType(StrEnum):
    VOLUME = "Volume"
    WILDCARD = "Wildcard"

    def __str__(self) -> str:
        return str(self.value)
