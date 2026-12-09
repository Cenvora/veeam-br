from enum import StrEnum


class EStorageSnapshotFiltersOrderColumn(StrEnum):
    CREATIONTIME = "CreationTime"
    IMMUTABILITYEXPIRESAT = "ImmutabilityExpiresAt"
    NAME = "Name"
    SIZEBYTES = "SizeBytes"
    TYPE = "Type"
    VMSCOUNT = "VmsCount"

    def __str__(self) -> str:
        return str(self.value)
