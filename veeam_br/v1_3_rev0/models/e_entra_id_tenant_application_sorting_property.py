from enum import StrEnum


class EEntraIdTenantApplicationSortingProperty(StrEnum):
    APPLICATIONTYPE = "applicationType"
    DESCRIPTION = "description"
    DISPLAYNAME = "displayName"
    ENABLED = "enabled"
    LASTRESTOREPOINT = "lastRestorePoint"
    OBJECTID = "objectId"
    TAGS = "tags"

    def __str__(self) -> str:
        return str(self.value)
