from enum import StrEnum


class EConfigBackupSMTPSettingsType(StrEnum):
    CUSTOM = "Custom"
    GLOBAL = "Global"

    def __str__(self) -> str:
        return str(self.value)
