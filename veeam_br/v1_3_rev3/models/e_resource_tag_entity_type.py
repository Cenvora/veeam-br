from enum import Enum


class EResourceTagEntityType(str, Enum):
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
