from enum import StrEnum


class EEntraIdTenantConditionalAccessPolicySortingProperty(StrEnum):
    DISPLAYNAME = "DisplayName"
    LASTRESTOREPOINT = "LastRestorePoint"
    OBJECTID = "ObjectId"
    STATE = "State"

    def __str__(self) -> str:
        return str(self.value)
