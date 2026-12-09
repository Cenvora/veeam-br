from enum import Enum


class EAgentQuickBackupStatus(str, Enum):
    BACKUPJOBINPROGRESS = "BackupJobInProgress"
    BACKUPJOBNOTFOUND = "BackupJobNotFound"
    FULLBACKUPNOTFOUND = "FullBackupNotFound"
    INVALIDENCRYPTIONSTATE = "InvalidEncryptionState"
    QUEUED = "Queued"

    def __str__(self) -> str:
        return str(self.value)
