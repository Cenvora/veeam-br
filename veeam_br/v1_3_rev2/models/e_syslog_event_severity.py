from enum import StrEnum


class ESyslogEventSeverity(StrEnum):
    ERROR = "Error"
    INFO = "Info"
    WARNING = "Warning"

    def __str__(self) -> str:
        return str(self.value)
