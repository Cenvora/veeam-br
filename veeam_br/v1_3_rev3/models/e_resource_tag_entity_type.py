from enum import StrEnum


class EResourceTagEntityType(StrEnum):
    BACKUP = "Backup"
    BACKUPREPOSITORY = "BackupRepository"
    CREDENTIALS = "Credentials"
    ENCRYPTIONPASSWORD = "EncryptionPassword"
    FILESERVER = "FileServer"
    INVENTORYOBJECT = "InventoryObject"
    JOB = "Job"
    KMSSERVER = "KmsServer"
    MANAGEDSERVER = "ManagedServer"
    OBJECTSTORAGESERVER = "ObjectStorageServer"
    PROTECTIONGROUP = "ProtectionGroup"
    REPLICA = "Replica"
    ROLE = "Role"
    SCALEOUTBACKUPREPOSITORY = "ScaleOutBackupRepository"

    def __str__(self) -> str:
        return str(self.value)
