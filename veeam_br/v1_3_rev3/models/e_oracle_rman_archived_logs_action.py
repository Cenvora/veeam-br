from enum import Enum


class EOracleRmanArchivedLogsAction(str, Enum):
    DELETE = "Delete"
    KEEP = "Keep"

    def __str__(self) -> str:
        return str(self.value)
