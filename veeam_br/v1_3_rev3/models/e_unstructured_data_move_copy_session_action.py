from enum import StrEnum


class EUnstructuredDataMoveCopySessionAction(StrEnum):
    RETRY = "Retry"

    def __str__(self) -> str:
        return str(self.value)
