from enum import StrEnum


class EColdStorageOperationType(StrEnum):
    BACKUPTRANSFER = "BackupTransfer"
    FLRBLOBS = "FlrBlobs"
    GFSMETADATADOWNLOAD = "GfsMetadataDownload"
    HEALTHCHECK = "HealthCheck"
    METADOWNLOAD = "MetaDownload"
    RESTOREPOINTBLOBS = "RestorePointBlobs"

    def __str__(self) -> str:
        return str(self.value)
