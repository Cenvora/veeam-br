from enum import StrEnum


class EFlrRestoreType(StrEnum):
    KEEP = "Keep"
    OVERWRITE = "Overwrite"
    PERMISSIONONLY = "PermissionOnly"

    def __str__(self) -> str:
        return str(self.value)
