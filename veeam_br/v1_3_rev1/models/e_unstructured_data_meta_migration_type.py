from enum import StrEnum


class EUnstructuredDataMetaMigrationType(StrEnum):
    CHECKEXISTENCE = "CheckExistence"
    COPYMETAFROMCACHE = "CopyMetaFromCache"
    DOWNLOADMETAFROMARCHIVE = "DownloadMetaFromArchive"

    def __str__(self) -> str:
        return str(self.value)
