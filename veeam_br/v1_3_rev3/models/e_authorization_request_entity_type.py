from enum import StrEnum


class EAuthorizationRequestEntityType(StrEnum):
    ADMINAPPROVAL = "AdminApproval"
    BACKUP = "Backup"
    CONFIGURATIONBACKUP = "ConfigurationBackup"
    INFO = "Info"
    INFRAITEM = "InfraItem"
    LOGBACKUP = "LogBackup"
    SANSNAPSHOT = "SanSnapshot"
    SAVEINFRAITEM = "SaveInfraItem"
    SERVICEPROVIDER = "ServiceProvider"
    STORAGE = "Storage"
    VBRSECURITYSETTINGS = "VbrSecuritySettings"

    def __str__(self) -> str:
        return str(self.value)
