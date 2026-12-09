from enum import Enum


class EUnstructuredDataMoveCopySessionAction(str, Enum):
    RETRY = "Retry"

    def __str__(self) -> str:
        return str(self.value)
