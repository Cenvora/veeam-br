from enum import Enum


class EPublishBackupContentModeType(str, Enum):
    FUSELINUXMOUNT = "FUSELinuxMount"
    ISCSITARGET = "ISCSITarget"
    ISCSIWINDOWSMOUNT = "ISCSIWindowsMount"
    MANAGEDSERVER = "ManagedServer"
    ORIGINALHOST = "OriginalHost"

    def __str__(self) -> str:
        return str(self.value)
