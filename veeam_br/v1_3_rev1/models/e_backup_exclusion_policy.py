from enum import StrEnum


class EBackupExclusionPolicy(StrEnum):
    DISABLED = "Disabled"
    EXCLUDEONLY = "ExcludeOnly"
    INCLUDEONLY = "IncludeOnly"

    def __str__(self) -> str:
        return str(self.value)
