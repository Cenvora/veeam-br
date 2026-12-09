from enum import StrEnum


class EAgentBackupPolicyDestinationType(StrEnum):
    BACKUPREPOSITORY = "BackupRepository"
    CLOUDCONNECTREPOSITORY = "CloudConnectRepository"
    LOCALSTORAGE = "LocalStorage"
    SHAREDFOLDER = "SharedFolder"

    def __str__(self) -> str:
        return str(self.value)
