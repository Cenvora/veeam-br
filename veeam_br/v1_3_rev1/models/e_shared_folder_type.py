from enum import StrEnum


class ESharedFolderType(StrEnum):
    NFS = "NFS"
    SMB = "SMB"

    def __str__(self) -> str:
        return str(self.value)
