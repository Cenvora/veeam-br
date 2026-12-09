from enum import StrEnum


class ETaskState(StrEnum):
    STARTING = "Starting"
    STOPPED = "Stopped"
    STOPPING = "Stopping"
    WORKING = "Working"

    def __str__(self) -> str:
        return str(self.value)
