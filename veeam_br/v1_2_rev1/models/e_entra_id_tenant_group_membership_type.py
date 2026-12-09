from enum import StrEnum


class EEntraIdTenantGroupMembershipType(StrEnum):
    ASSIGNED = "Assigned"
    DYNAMIC = "Dynamic"

    def __str__(self) -> str:
        return str(self.value)
