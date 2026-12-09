from enum import StrEnum


class ECredentialsFiltersOrderColumn(StrEnum):
    DESCRIPTION = "Description"
    USERNAME = "Username"

    def __str__(self) -> str:
        return str(self.value)
