from enum import StrEnum


class EEntraIdTenantGroupSortingProperty(StrEnum):
    ARCHIVED = "Archived"
    DESCRIPTION = "Description"
    DISPLAYNAME = "DisplayName"
    GROUPTYPE = "GroupType"
    LASTRESTOREPOINT = "LastRestorePoint"
    MAILENABLED = "MailEnabled"
    MEMBERSHIPTYPE = "MembershipType"
    OBJECTID = "ObjectId"
    VISIBILITY = "Visibility"

    def __str__(self) -> str:
        return str(self.value)
