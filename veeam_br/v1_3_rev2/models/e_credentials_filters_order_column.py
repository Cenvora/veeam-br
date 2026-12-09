from enum import StrEnum


class ECredentialsFiltersOrderColumn(StrEnum):
    CREATIONTIME = "CreationTime"
    DESCRIPTION = "Description"
    TYPE = "Type"
    USERNAME = "Username"

    def __str__(self) -> str:
        return str(self.value)
