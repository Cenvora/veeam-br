from enum import StrEnum


class ExportLogsType(StrEnum):
    ALL = "All"
    DATERANGE = "DateRange"

    def __str__(self) -> str:
        return str(self.value)
