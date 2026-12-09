from enum import StrEnum


class EInstalledLicenseStatus(StrEnum):
    EXPIRED = "Expired"
    INVALID = "Invalid"
    VALID = "Valid"

    def __str__(self) -> str:
        return str(self.value)
