from enum import Enum


class EActiveDirectoryDcMappingType(str, Enum):
    AUTO = "Auto"
    MANUAL = "Manual"
    NONE = "None"

    def __str__(self) -> str:
        return str(self.value)
