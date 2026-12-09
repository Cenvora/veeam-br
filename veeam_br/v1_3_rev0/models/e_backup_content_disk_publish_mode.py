from enum import StrEnum


class EBackupContentDiskPublishMode(StrEnum):
    FUSE = "Fuse"
    ISCSI = "ISCSI"

    def __str__(self) -> str:
        return str(self.value)
