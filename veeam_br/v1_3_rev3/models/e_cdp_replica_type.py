from enum import StrEnum


class ECdpReplicaType(StrEnum):
    CDP = "CDP"

    def __str__(self) -> str:
        return str(self.value)
