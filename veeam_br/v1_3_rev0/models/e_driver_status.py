from enum import StrEnum


class EDriverStatus(StrEnum):
    FAILED = "Failed"
    INSTALLED = "Installed"
    NOTINSTALLED = "NotInstalled"
    STOPPED = "Stopped"
    UNKNOWN = "Unknown"
    UPGRADEAVAILABLE = "UpgradeAvailable"

    def __str__(self) -> str:
        return str(self.value)
