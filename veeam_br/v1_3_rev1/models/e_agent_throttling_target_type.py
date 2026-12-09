from enum import StrEnum


class EAgentThrottlingTargetType(StrEnum):
    ALLHOSTS = "AllHosts"
    SERVERS = "Servers"
    WORKSTATIONS = "Workstations"

    def __str__(self) -> str:
        return str(self.value)
