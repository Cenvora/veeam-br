from enum import Enum


class EFlrRestoreType(str, Enum):
    CHANGEDONLYKEEP = "ChangedOnlyKeep"
    CHANGEDONLYOVERWRITE = "ChangedOnlyOverwrite"
    KEEP = "Keep"
    OVERWRITE = "Overwrite"
    PERMISSIONONLY = "PermissionOnly"

    def __str__(self) -> str:
        return str(self.value)
