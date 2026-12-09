from enum import Enum


class EBackupJobSecondaryDestinationFeatureType(str, Enum):
    ARCHIVING = "Archiving"
    PRODUCTIONSNAPSHOT = "ProductionSnapshot"
    SNAPSHOTREPLICATION = "SnapshotReplication"
    SYNCREPLICATION = "SyncReplication"

    def __str__(self) -> str:
        return str(self.value)
