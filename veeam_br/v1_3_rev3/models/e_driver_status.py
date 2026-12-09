from enum import StrEnum


class EDriverStatus(StrEnum):
    FAILED = "Failed"
    INSTALLED = "Installed"
    INSTALLEDREBOOTREQUIRED = "InstalledRebootRequired"
    NOTINSTALLED = "NotInstalled"
    NOTINSTALLEDREBOOTREQUIRED = "NotInstalledRebootRequired"
    STOPPED = "Stopped"
    UNKNOWN = "Unknown"
    UPGRADEAVAILABLE = "UpgradeAvailable"

    def __str__(self) -> str:
        return str(self.value)
