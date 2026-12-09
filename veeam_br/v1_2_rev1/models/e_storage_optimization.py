from enum import StrEnum


class EStorageOptimization(StrEnum):
    LANTARGET = "LANTarget"
    LOCALTARGET = "LocalTarget"
    LOCALTARGETLARGE = "LocalTargetLarge"
    LOCALTARGETLARGE4096 = "LocalTargetLarge4096"
    LOCALTARGETLARGE8192 = "LocalTargetLarge8192"
    WANTARGET = "WANTarget"

    def __str__(self) -> str:
        return str(self.value)
