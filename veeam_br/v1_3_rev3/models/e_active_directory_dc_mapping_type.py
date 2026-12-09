from enum import StrEnum


class EActiveDirectoryDcMappingType(StrEnum):
    AUTO = "Auto"
    MANUAL = "Manual"
    NONE = "None"

    def __str__(self) -> str:
        return str(self.value)
