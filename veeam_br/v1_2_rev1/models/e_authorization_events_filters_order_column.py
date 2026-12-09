from enum import StrEnum


class EAuthorizationEventsFiltersOrderColumn(StrEnum):
    CREATIONTIME = "CreationTime"
    EXPIRATIONTIME = "ExpirationTime"
    NAME = "Name"
    PROCESSEDTIME = "ProcessedTime"
    STATE = "State"

    def __str__(self) -> str:
        return str(self.value)
