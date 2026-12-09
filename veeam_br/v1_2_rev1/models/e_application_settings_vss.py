from enum import StrEnum


class EApplicationSettingsVSS(StrEnum):
    DISABLED = "disabled"
    IGNOREFAILURES = "ignoreFailures"
    REQUIRESUCCESS = "requireSuccess"

    def __str__(self) -> str:
        return str(self.value)
