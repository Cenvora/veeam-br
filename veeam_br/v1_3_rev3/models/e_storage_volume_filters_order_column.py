from enum import Enum


class EStorageVolumeFiltersOrderColumn(str, Enum):
    LASTSNAPSHOTAT = "LastSnapshotAt"
    NAME = "Name"
    SIZEBYTES = "SizeBytes"
    SNAPSHOTCOUNT = "SnapshotCount"

    def __str__(self) -> str:
        return str(self.value)
