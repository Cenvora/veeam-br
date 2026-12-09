from enum import StrEnum


class EAgentVolumesBackupMode(StrEnum):
    ALLVOLUMESEXCEPT = "AllVolumesExcept"
    SELECTEDVOLUMES = "SelectedVolumes"

    def __str__(self) -> str:
        return str(self.value)
