from enum import StrEnum


class EAgentsRecoveryAppliancesStateFilter(StrEnum):
    ALL = "All"
    CONNECTED = "Connected"
    DISCONNECTED = "Disconnected"

    def __str__(self) -> str:
        return str(self.value)
