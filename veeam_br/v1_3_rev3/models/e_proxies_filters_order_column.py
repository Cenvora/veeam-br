from enum import StrEnum


class EProxiesFiltersOrderColumn(StrEnum):
    DESCRIPTION = "Description"
    HOSTNAME = "HostName"
    NAME = "Name"
    STATUS = "Status"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
