from enum import StrEnum


class EAntivirusScanState(StrEnum):
    FINISHED = "Finished"
    INPROGRESS = "InProgress"
    NOTSTARTED = "NotStarted"

    def __str__(self) -> str:
        return str(self.value)
