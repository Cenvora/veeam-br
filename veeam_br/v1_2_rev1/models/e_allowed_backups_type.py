from enum import StrEnum


class EAllowedBackupsType(StrEnum):
    ALL = "All"
    FULLSONLY = "FullsOnly"
    INCREMENTSONLY = "IncrementsOnly"
    NONE = "None"

    def __str__(self) -> str:
        return str(self.value)
