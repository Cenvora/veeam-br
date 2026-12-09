from enum import StrEnum


class ESMBShareServerProcessingMode(StrEnum):
    DIRECT = "Direct"
    STORAGESNAPSHOT = "StorageSnapshot"
    VSSSNAPSHOT = "VSSSnapshot"

    def __str__(self) -> str:
        return str(self.value)
