from enum import StrEnum


class EBackupExclusionPolicy(StrEnum):
    DISABLED = "disabled"
    EXCLUDEONLY = "excludeOnly"
    INCLUDEONLY = "includeOnly"

    def __str__(self) -> str:
        return str(self.value)
