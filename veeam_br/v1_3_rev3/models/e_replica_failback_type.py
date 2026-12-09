from enum import StrEnum


class EReplicaFailbackType(StrEnum):
    CUSTOMIZED = "Customized"
    ORIGINALLOCATION = "OriginalLocation"
    ORIGINALVM = "OriginalVM"

    def __str__(self) -> str:
        return str(self.value)
