from enum import StrEnum


class EReplicaType(StrEnum):
    CDP = "CDP"
    REGULAR = "Regular"

    def __str__(self) -> str:
        return str(self.value)
