from enum import StrEnum


class EEntraIdTenantItemType(StrEnum):
    ADMINUNIT = "AdminUnit"
    APPLICATION = "Application"
    CONDITIONALACCESSPOLICY = "ConditionalAccessPolicy"
    GROUP = "Group"
    ROLE = "Role"
    USER = "User"

    def __str__(self) -> str:
        return str(self.value)
