from enum import StrEnum


class EAzureInstantRecoveryMountState(StrEnum):
    MIGRATING = "Migrating"
    READY = "Ready"
    READYTOSWITCH = "ReadyToSwitch"
    STARTING = "Starting"
    STOPPED = "Stopped"
    STOPPING = "Stopping"
    SWITCHING = "Switching"

    def __str__(self) -> str:
        return str(self.value)
