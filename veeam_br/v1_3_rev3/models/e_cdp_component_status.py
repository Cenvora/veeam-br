from enum import StrEnum


class ECdpComponentStatus(StrEnum):
    EXCLUDED = "Excluded"
    FAILED = "Failed"
    INSTALLED = "Installed"
    NOTINITIALIZED = "NotInitialized"
    NOTINSTALLED = "NotInstalled"
    UNKNOWN = "Unknown"
    UNSUPPORTEDOS = "UnsupportedOS"
    UPGRADEFAILED = "UpgradeFailed"
    UPGRADEREQUIRED = "UpgradeRequired"

    def __str__(self) -> str:
        return str(self.value)
