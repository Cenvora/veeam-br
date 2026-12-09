from enum import StrEnum


class EAgentsRecoveryApplianceOperationType(StrEnum):
    DOWNLOADLOGS = "DownloadLogs"
    INSTALLDRIVERS = "InstallDrivers"
    REBOOT = "Reboot"

    def __str__(self) -> str:
        return str(self.value)
