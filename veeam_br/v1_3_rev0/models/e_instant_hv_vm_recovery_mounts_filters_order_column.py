from enum import StrEnum


class EInstantHvVMRecoveryMountsFiltersOrderColumn(StrEnum):
    HOSTNAME = "hostName"
    JOBNAME = "jobName"
    RESTOREPOINTDATE = "restorePointDate"
    STATE = "state"
    VMNAME = "vmName"

    def __str__(self) -> str:
        return str(self.value)
