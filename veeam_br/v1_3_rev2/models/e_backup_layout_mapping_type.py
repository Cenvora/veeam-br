from enum import StrEnum


class EBackupLayoutMappingType(StrEnum):
    CUSTOM = "Custom"
    TOORIGINALLAYOUT = "ToOriginalLayout"

    def __str__(self) -> str:
        return str(self.value)
