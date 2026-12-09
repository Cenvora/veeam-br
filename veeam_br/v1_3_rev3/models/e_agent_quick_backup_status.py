from enum import StrEnum


class EAgentQuickBackupStatus(StrEnum):
    BACKUPJOBINPROGRESS = "BackupJobInProgress"
    BACKUPJOBNOTFOUND = "BackupJobNotFound"
    FULLBACKUPNOTFOUND = "FullBackupNotFound"
    INVALIDENCRYPTIONSTATE = "InvalidEncryptionState"
    QUEUED = "Queued"

    def __str__(self) -> str:
        return str(self.value)
