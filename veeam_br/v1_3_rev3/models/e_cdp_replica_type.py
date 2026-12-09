from enum import Enum


class ECdpReplicaType(str, Enum):
    CDP = "CDP"

    def __str__(self) -> str:
        return str(self.value)
