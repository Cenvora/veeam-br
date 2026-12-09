from enum import StrEnum


class ESapHanaLogBackupMode(StrEnum):
    SAPHANAMANAGED = "SapHanaManaged"
    VEEAMMANAGED = "VeeamManaged"

    def __str__(self) -> str:
        return str(self.value)
