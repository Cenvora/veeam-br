from enum import StrEnum


class EPostBackupAction(StrEnum):
    HIBERNATE = "Hibernate"
    KEEPRUNNING = "KeepRunning"
    SHUTDOWN = "Shutdown"
    SLEEP = "Sleep"

    def __str__(self) -> str:
        return str(self.value)
