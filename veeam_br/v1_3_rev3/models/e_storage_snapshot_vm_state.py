from enum import Enum


class EStorageSnapshotVmState(str, Enum):
    APPCONSISTENT = "AppConsistent"
    APPCONSISTENTVEEAMSNAPSHOT = "AppConsistentVeeamSnapshot"
    CRASHCONSISTENT = "CrashConsistent"
    CRASHCONSISTENTVEEAMSNAPSHOT = "CrashConsistentVeeamSnapshot"
    UNKNOWN = "Unknown"

    def __str__(self) -> str:
        return str(self.value)
