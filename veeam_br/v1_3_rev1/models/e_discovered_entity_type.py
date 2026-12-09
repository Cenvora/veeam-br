from enum import StrEnum


class EDiscoveredEntityType(StrEnum):
    ACTIVEDIRECTORY = "ActiveDirectory"
    CLUSTER = "Cluster"
    COMPUTER = "Computer"

    def __str__(self) -> str:
        return str(self.value)
