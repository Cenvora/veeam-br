from enum import StrEnum


class EStorageSnapshotVmFiltersOrderColumn(StrEnum):
    NAME = "Name"
    SIZEBYTES = "SizeBytes"

    def __str__(self) -> str:
        return str(self.value)
