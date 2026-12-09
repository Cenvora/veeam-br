from enum import StrEnum


class EBackupScriptProcessingMode(StrEnum):
    DISABLEEXEC = "disableExec"
    IGNOREEXECFAILURES = "ignoreExecFailures"
    REQUIRESUCCESS = "requireSuccess"

    def __str__(self) -> str:
        return str(self.value)
