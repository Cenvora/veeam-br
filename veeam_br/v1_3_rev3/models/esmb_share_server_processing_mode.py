from enum import StrEnum


class ESMBShareServerProcessingMode(StrEnum):
    DIRECT = "Direct"
    EXTERNALSNAPSHOT = "ExternalSnapshot"
    STORAGESNAPSHOT = "StorageSnapshot"
    VSSSNAPSHOT = "VSSSnapshot"

    def __str__(self) -> str:
        return str(self.value)
