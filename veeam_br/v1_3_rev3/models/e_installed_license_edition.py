from enum import StrEnum


class EInstalledLicenseEdition(StrEnum):
    COMMUNITY = "Community"
    ENTERPRISE = "Enterprise"
    ENTERPRISEPLUS = "EnterprisePlus"
    STANDARD = "Standard"
    UNSPECIFIED = "Unspecified"

    def __str__(self) -> str:
        return str(self.value)
