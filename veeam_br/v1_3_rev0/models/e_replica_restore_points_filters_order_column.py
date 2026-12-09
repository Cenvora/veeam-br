from enum import StrEnum


class EReplicaRestorePointsFiltersOrderColumn(StrEnum):
    CREATIONTIME = "CreationTime"
    NAME = "Name"
    PLATFORMID = "PlatformId"
    REPLICAID = "ReplicaId"

    def __str__(self) -> str:
        return str(self.value)
