from enum import StrEnum


class EPlatformPluginVMRestoreType(StrEnum):
    REDHATOPENSTACKCUSTOMIZED = "RedHatOpenStackCustomized"
    REDHATOPENSTACKORIGINALLOCATION = "RedHatOpenStackOriginalLocation"
    VIRTUOZZOCUSTOMIZED = "VirtuozzoCustomized"
    VIRTUOZZOORIGINALLOCATION = "VirtuozzoOriginalLocation"

    def __str__(self) -> str:
        return str(self.value)
