from enum import StrEnum


class ESoftwareApplianceEventsFiltersOrderColumn(StrEnum):
    CREATEDBY = "CreatedBy"
    CREATIONTIME = "CreationTime"
    DESCRIPTION = "Description"
    NAME = "Name"
    RECEIVEDTIME = "ReceivedTime"
    SEVERITY = "Severity"

    def __str__(self) -> str:
        return str(self.value)
