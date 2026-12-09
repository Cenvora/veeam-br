from enum import StrEnum


class EBackupScriptProcessingMode(StrEnum):
    DISABLEEXEC = "DisableExec"
    IGNOREEXECFAILURES = "IgnoreExecFailures"
    REQUIRESUCCESS = "RequireSuccess"

    def __str__(self) -> str:
        return str(self.value)
