from enum import StrEnum


class EOracleRmanArchivedLogsAction(StrEnum):
    DELETE = "Delete"
    KEEP = "Keep"

    def __str__(self) -> str:
        return str(self.value)
