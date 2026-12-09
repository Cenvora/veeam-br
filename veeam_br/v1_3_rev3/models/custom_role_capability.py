from enum import Enum


class CustomRoleCapability(str, Enum):
    MANAGEBACKUPS = "ManageBackups"
    MANAGECOMPANY = "ManageCompany"
    MANAGERESTORES = "ManageRestores"
    MANAGEROLES = "ManageRoles"

    def __str__(self) -> str:
        return str(self.value)
