from enum import StrEnum


class ECloudCredentialsFiltersOrderColumn(StrEnum):
    DESCRIPTION = "Description"
    LASTMODIFIED = "LastModified"
    NAME = "Name"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
