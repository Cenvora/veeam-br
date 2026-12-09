from enum import StrEnum


class ETaskType(StrEnum):
    COMMON = "Common"
    FLRDOWNLOAD = "FlrDownload"
    FLRRESTORE = "FlrRestore"
    FLRSEARCH = "FlrSearch"
    HIERARCHYRESCAN = "HierarchyRescan"

    def __str__(self) -> str:
        return str(self.value)
