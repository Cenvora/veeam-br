from enum import StrEnum


class ERepositoryStatesFiltersOrderColumn(StrEnum):
    CAPACITYGB = "CapacityGB"
    DESCRIPTION = "Description"
    FREEGB = "FreeGB"
    HOST = "Host"
    MEMBERSHIP = "Membership"
    NAME = "Name"
    PATH = "Path"
    STATUS = "Status"
    TYPE = "Type"
    USEDSPACEGB = "UsedSpaceGB"

    def __str__(self) -> str:
        return str(self.value)
