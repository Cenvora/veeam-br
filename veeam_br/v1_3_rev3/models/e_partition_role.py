from enum import StrEnum


class EPartitionRole(StrEnum):
    BOOT = "Boot"
    MSR = "Msr"
    NONE = "None"
    RECOVERY = "Recovery"
    SYSTEM = "System"

    def __str__(self) -> str:
        return str(self.value)
