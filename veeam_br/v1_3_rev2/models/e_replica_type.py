from enum import StrEnum


class EReplicaType(StrEnum):
    CDP = "CDP"
    SNAPSHOT = "Snapshot"

    def __str__(self) -> str:
        return str(self.value)
