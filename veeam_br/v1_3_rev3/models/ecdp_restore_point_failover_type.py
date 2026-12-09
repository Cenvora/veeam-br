from enum import Enum


class ECDPRestorePointFailoverType(str, Enum):
    CUSTOM = "Custom"
    LATESTAPPCONSISTENT = "LatestAppConsistent"
    LATESTCRASHCONSISTENT = "LatestCrashConsistent"

    def __str__(self) -> str:
        return str(self.value)
