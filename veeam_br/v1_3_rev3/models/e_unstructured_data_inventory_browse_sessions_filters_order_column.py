from enum import StrEnum


class EUnstructuredDataInventoryBrowseSessionsFiltersOrderColumn(StrEnum):
    SERVERNAME = "ServerName"

    def __str__(self) -> str:
        return str(self.value)
