from enum import StrEnum


class EAgentStatus(StrEnum):
    FAILED = "Failed"
    INSTALLED = "Installed"
    NOTINITIALIZED = "NotInitialized"
    NOTINSTALLED = "NotInstalled"
    UNKNOWN = "Unknown"
    UNSUPPORTEDOPERATINGSYSTEM = "UnsupportedOperatingSystem"
    UPGRADEREQUIRED = "UpgradeRequired"

    def __str__(self) -> str:
        return str(self.value)
