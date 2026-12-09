from enum import StrEnum


class EMoveCopySessionAction(StrEnum):
    FORGETFAILED = "ForgetFailed"
    RETRY = "Retry"
    STOPANDUNDO = "StopAndUndo"

    def __str__(self) -> str:
        return str(self.value)
