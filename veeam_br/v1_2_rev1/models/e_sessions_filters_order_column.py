from enum import StrEnum


class ESessionsFiltersOrderColumn(StrEnum):
    CREATIONTIME = "CreationTime"
    ENDTIME = "EndTime"
    NAME = "Name"
    RESULT = "Result"
    SESSIONTYPE = "SessionType"
    STATE = "State"

    def __str__(self) -> str:
        return str(self.value)
