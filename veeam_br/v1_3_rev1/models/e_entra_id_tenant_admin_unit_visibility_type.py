from enum import StrEnum


class EEntraIdTenantAdminUnitVisibilityType(StrEnum):
    HIDDEN = "Hidden"
    PUBLIC = "Public"

    def __str__(self) -> str:
        return str(self.value)
