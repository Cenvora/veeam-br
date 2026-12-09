from enum import StrEnum


class ECDPRestorePointFailoverType(StrEnum):
    CUSTOM = "Custom"
    LATESTAPPCONSISTENT = "LatestAppConsistent"
    LATESTCRASHCONSISTENT = "LatestCrashConsistent"

    def __str__(self) -> str:
        return str(self.value)
