from enum import StrEnum


class EInstantRecoveryMountState(StrEnum):
    DISMOUNTING = "Dismounting"
    FAILED = "Failed"
    MOUNTED = "Mounted"
    MOUNTING = "Mounting"

    def __str__(self) -> str:
        return str(self.value)
