from enum import StrEnum


class ETargetRepositoryType(StrEnum):
    ARCHIVETIER = "ArchiveTier"
    BACKUP = "Backup"
    BACKUPCOPY = "BackupCopy"
    CAPACITYTIER = "CapacityTier"
    OBJECTSTORAGE = "ObjectStorage"
    PERFORMANCETIER = "PerformanceTier"
    SNAPSHOT = "Snapshot"
    SNAPSHOTCOPY = "SnapshotCopy"
    STANDALONE = "Standalone"

    def __str__(self) -> str:
        return str(self.value)
