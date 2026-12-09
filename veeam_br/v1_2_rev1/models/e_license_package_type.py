from enum import StrEnum


class ELicensePackageType(StrEnum):
    BACKUP = "Backup"
    ESSENTIALS = "Essentials"
    INVALID = "Invalid"
    ONE = "One"
    STARTER = "Starter"
    SUITE = "Suite"

    def __str__(self) -> str:
        return str(self.value)
