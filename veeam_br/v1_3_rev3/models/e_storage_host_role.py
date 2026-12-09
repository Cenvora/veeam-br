from enum import StrEnum


class EStorageHostRole(StrEnum):
    EPBACKUP = "EpBackup"
    IRISBACKUP = "IrisBackup"
    NASBACKUP = "NasBackup"
    NDMP = "Ndmp"
    VIBACKUP = "ViBackup"

    def __str__(self) -> str:
        return str(self.value)
