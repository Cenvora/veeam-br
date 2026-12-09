from enum import StrEnum


class EReplicaState(StrEnum):
    FAILBACK = "Failback"
    FAILEDFAILOVER = "FailedFailover"
    FAILOVER = "Failover"
    INITIALSYNC = "InitialSync"
    PERMANENTFAILOVER = "PermanentFailover"
    PROCESSING = "Processing"
    READY = "Ready"
    READYTOSWITCH = "ReadyToSwitch"
    SUREBACKUP = "SureBackup"

    def __str__(self) -> str:
        return str(self.value)
