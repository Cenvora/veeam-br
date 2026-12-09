from enum import StrEnum


class EEntraIdTenantApplicationSortingProperty(StrEnum):
    APPLICATIONTYPE = "ApplicationType"
    DESCRIPTION = "Description"
    DISPLAYNAME = "DisplayName"
    ENABLED = "Enabled"
    LASTRESTOREPOINT = "LastRestorePoint"
    OBJECTID = "ObjectId"
    TAGS = "Tags"

    def __str__(self) -> str:
        return str(self.value)
