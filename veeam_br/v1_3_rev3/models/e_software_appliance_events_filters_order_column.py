from enum import Enum


class ESoftwareApplianceEventsFiltersOrderColumn(str, Enum):
    CREATEDBY = "CreatedBy"
    CREATIONTIME = "CreationTime"
    DESCRIPTION = "Description"
    NAME = "Name"
    RECEIVEDTIME = "ReceivedTime"
    SEVERITY = "Severity"

    def __str__(self) -> str:
        return str(self.value)
