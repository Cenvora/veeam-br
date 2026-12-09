from enum import StrEnum


class EInstanceLicenseWorkloadRole(StrEnum):
    SERVER = "Server"
    WORKSTATION = "Workstation"

    def __str__(self) -> str:
        return str(self.value)
