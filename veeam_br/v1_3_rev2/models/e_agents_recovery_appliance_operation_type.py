from enum import StrEnum


class EAgentsRecoveryApplianceOperationType(StrEnum):
    REBOOT = "Reboot"

    def __str__(self) -> str:
        return str(self.value)
