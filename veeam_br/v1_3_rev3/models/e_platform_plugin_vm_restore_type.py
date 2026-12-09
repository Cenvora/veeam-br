from enum import Enum


class EPlatformPluginVMRestoreType(str, Enum):
    REDHATOPENSTACKCUSTOMIZED = "RedHatOpenStackCustomized"
    REDHATOPENSTACKORIGINALLOCATION = "RedHatOpenStackOriginalLocation"
    VIRTUOZZOCUSTOMIZED = "VirtuozzoCustomized"
    VIRTUOZZOORIGINALLOCATION = "VirtuozzoOriginalLocation"

    def __str__(self) -> str:
        return str(self.value)
