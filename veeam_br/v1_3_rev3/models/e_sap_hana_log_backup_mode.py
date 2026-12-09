from enum import Enum


class ESapHanaLogBackupMode(str, Enum):
    SAPHANAMANAGED = "SapHanaManaged"
    VEEAMMANAGED = "VeeamManaged"

    def __str__(self) -> str:
        return str(self.value)
