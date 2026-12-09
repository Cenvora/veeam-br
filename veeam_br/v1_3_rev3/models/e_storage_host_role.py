from enum import Enum


class EStorageHostRole(str, Enum):
    EPBACKUP = "EpBackup"
    IRISBACKUP = "IrisBackup"
    NASBACKUP = "NasBackup"
    NDMP = "Ndmp"
    VIBACKUP = "ViBackup"

    def __str__(self) -> str:
        return str(self.value)
