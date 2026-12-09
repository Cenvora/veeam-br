from enum import StrEnum


class EJobAgentType(StrEnum):
    FAILOVERCLUSTER = "FailoverCluster"
    SERVER = "Server"
    WORKSTATION = "Workstation"

    def __str__(self) -> str:
        return str(self.value)
