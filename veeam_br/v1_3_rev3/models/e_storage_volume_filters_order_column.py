from enum import StrEnum


class EStorageVolumeFiltersOrderColumn(StrEnum):
    LASTSNAPSHOTAT = "LastSnapshotAt"
    NAME = "Name"
    SIZEBYTES = "SizeBytes"
    SNAPSHOTCOUNT = "SnapshotCount"

    def __str__(self) -> str:
        return str(self.value)
