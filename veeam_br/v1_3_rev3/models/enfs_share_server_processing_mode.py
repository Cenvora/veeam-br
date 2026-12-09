from enum import StrEnum


class ENFSShareServerProcessingMode(StrEnum):
    DIRECT = "Direct"
    EXTERNALSNAPSHOT = "ExternalSnapshot"
    STORAGESNAPSHOT = "StorageSnapshot"

    def __str__(self) -> str:
        return str(self.value)
