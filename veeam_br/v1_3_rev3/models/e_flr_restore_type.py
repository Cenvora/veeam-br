from enum import StrEnum


class EFlrRestoreType(StrEnum):
    CHANGEDONLYKEEP = "ChangedOnlyKeep"
    CHANGEDONLYOVERWRITE = "ChangedOnlyOverwrite"
    KEEP = "Keep"
    OVERWRITE = "Overwrite"
    PERMISSIONONLY = "PermissionOnly"

    def __str__(self) -> str:
        return str(self.value)
