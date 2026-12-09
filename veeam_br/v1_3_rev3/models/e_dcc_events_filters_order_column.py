from enum import StrEnum


class EDccEventsFiltersOrderColumn(StrEnum):
    DCCEVENT = "DccEvent"
    DETAILS = "Details"
    EVENTTIMEUTC = "EventTimeUtc"
    STATUS = "Status"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
