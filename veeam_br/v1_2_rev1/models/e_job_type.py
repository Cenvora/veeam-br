from enum import StrEnum


class EJobType(StrEnum):
    BACKUP = "Backup"
    CLOUDDIRECTORBACKUP = "CloudDirectorBackup"
    ENTRAIDAUDITLOGBACKUP = "EntraIDAuditLogBackup"
    ENTRAIDTENANTBACKUP = "EntraIDTenantBackup"
    FILEBACKUPCOPY = "FileBackupCopy"
    VSPHEREREPLICA = "VSphereReplica"

    def __str__(self) -> str:
        return str(self.value)
