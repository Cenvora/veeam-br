from enum import StrEnum


class EStorageSnapshotVmState(StrEnum):
    APPCONSISTENT = "AppConsistent"
    APPCONSISTENTVEEAMSNAPSHOT = "AppConsistentVeeamSnapshot"
    CRASHCONSISTENT = "CrashConsistent"
    CRASHCONSISTENTVEEAMSNAPSHOT = "CrashConsistentVeeamSnapshot"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
