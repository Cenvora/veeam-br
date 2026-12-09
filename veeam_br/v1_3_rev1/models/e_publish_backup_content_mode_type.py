from enum import StrEnum


class EPublishBackupContentModeType(StrEnum):
    FUSELINUXMOUNT = "FUSELinuxMount"
    ISCSITARGET = "ISCSITarget"
    ISCSIWINDOWSMOUNT = "ISCSIWindowsMount"

    def __str__(self) -> str:
        return str(self.value)
