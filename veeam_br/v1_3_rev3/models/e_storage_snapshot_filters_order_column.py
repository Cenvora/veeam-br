from enum import Enum


class EStorageSnapshotFiltersOrderColumn(str, Enum):
    CREATIONTIME = "CreationTime"
    IMMUTABILITYEXPIRESAT = "ImmutabilityExpiresAt"
    NAME = "Name"
    SIZEBYTES = "SizeBytes"
    TYPE = "Type"
    VMSCOUNT = "VmsCount"

    def __str__(self) -> str:
        return str(self.value)
