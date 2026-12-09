from enum import StrEnum


class EFlrRestoreModeType(StrEnum):
    CUSTOMIZED = "Customized"
    ORIGINALLOCATION = "OriginalLocation"

    def __str__(self) -> str:
        return str(self.value)
