from enum import StrEnum


class EInstalledLicenseCloudConnectMode(StrEnum):
    DISABLED = "Disabled"
    ENABLED = "Enabled"
    ENTERPRISE = "Enterprise"
    INVALID = "Invalid"

    def __str__(self) -> str:
        return str(self.value)
