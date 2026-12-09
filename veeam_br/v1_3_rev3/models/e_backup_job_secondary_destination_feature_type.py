from enum import StrEnum


class EBackupJobSecondaryDestinationFeatureType(StrEnum):
    ARCHIVING = "Archiving"
    PRODUCTIONSNAPSHOT = "ProductionSnapshot"
    SNAPSHOTREPLICATION = "SnapshotReplication"
    SYNCREPLICATION = "SyncReplication"

    def __str__(self) -> str:
        return str(self.value)
