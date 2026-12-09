from enum import StrEnum


class CustomRoleCapability(StrEnum):
    MANAGEBACKUPS = "ManageBackups"
    MANAGECOMPANY = "ManageCompany"
    MANAGERESTORES = "ManageRestores"
    MANAGEROLES = "ManageRoles"

    def __str__(self) -> str:
        return str(self.value)
