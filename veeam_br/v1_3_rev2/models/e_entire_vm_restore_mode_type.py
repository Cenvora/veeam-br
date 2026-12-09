from enum import StrEnum


class EEntireVMRestoreModeType(StrEnum):
    CUSTOMIZED = "Customized"
    ORIGINALLOCATION = "OriginalLocation"

    def __str__(self) -> str:
        return str(self.value)
