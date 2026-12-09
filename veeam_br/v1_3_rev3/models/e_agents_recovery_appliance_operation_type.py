from enum import Enum


class EAgentsRecoveryApplianceOperationType(str, Enum):
    DOWNLOADLOGS = "DownloadLogs"
    INSTALLDRIVERS = "InstallDrivers"
    REBOOT = "Reboot"

    def __str__(self) -> str:
        return str(self.value)
