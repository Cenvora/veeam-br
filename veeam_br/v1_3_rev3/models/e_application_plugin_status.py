from enum import StrEnum


class EApplicationPluginStatus(StrEnum):
    INSTALLED = "Installed"
    NOTINSTALLED = "NotInstalled"
    UPGRADEREQUIRED = "UpgradeRequired"

    def __str__(self) -> str:
        return str(self.value)
