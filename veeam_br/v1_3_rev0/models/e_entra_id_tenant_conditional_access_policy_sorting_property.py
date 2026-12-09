from enum import StrEnum


class EEntraIdTenantConditionalAccessPolicySortingProperty(StrEnum):
    DISPLAYNAME = "displayName"
    LASTRESTOREPOINT = "lastRestorePoint"
    OBJECTID = "objectId"
    STATE = "state"

    def __str__(self) -> str:
        return str(self.value)
