from enum import StrEnum


class EAgentVolumesBackupMode(StrEnum):
    ALLVOLUMESEXCEPT = "allVolumesExcept"
    SELECTEDVOLUMES = "selectedVolumes"

    def __str__(self) -> str:
        return str(self.value)
