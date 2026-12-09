from enum import StrEnum


class EInstantViVMRecoveryMountsFiltersOrderColumn(StrEnum):
    HOSTNAME = "HostName"
    JOBNAME = "JobName"
    RESTOREPOINTDATE = "RestorePointDate"
    STATE = "State"
    VMNAME = "VmName"

    def __str__(self) -> str:
        return str(self.value)
