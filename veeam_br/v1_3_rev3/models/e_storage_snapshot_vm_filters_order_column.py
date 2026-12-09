from enum import Enum


class EStorageSnapshotVmFiltersOrderColumn(str, Enum):
    NAME = "Name"
    SIZEBYTES = "SizeBytes"

    def __str__(self) -> str:
        return str(self.value)
