from enum import StrEnum


class EUnstructuredDataFLRRestoreMode(StrEnum):
    CUSTOM = "Custom"
    LATESTPOINT = "LatestPoint"

    def __str__(self) -> str:
        return str(self.value)
