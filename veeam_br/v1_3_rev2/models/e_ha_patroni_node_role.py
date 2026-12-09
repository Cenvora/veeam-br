from enum import StrEnum


class EHaPatroniNodeRole(StrEnum):
    LEADER = "Leader"
    REPLICA = "Replica"
    STANDBYLEADER = "StandbyLeader"
    SYNCSTANDBY = "SyncStandby"

    def __str__(self) -> str:
        return str(self.value)
