from enum import StrEnum


class EFlrMountModeServerType(StrEnum):
    HELPERAPPLIANCE = "HelperAppliance"
    HELPERHOST = "HelperHost"
    MOUNTSERVER = "MountServer"
    ORIGINALHOST = "OriginalHost"

    def __str__(self) -> str:
        return str(self.value)
