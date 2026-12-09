from enum import StrEnum


class ETaskFiltersOrderColumn(StrEnum):
    CREATIONTIME = "CreationTime"
    ENDTIME = "EndTime"
    NAME = "Name"
    RESULT = "Result"
    STATE = "State"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
