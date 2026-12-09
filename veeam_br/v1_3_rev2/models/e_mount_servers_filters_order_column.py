from enum import StrEnum


class EMountServersFiltersOrderColumn(StrEnum):
    TYPE = "Type"
    WRITECACHEFOLDER = "WriteCacheFolder"

    def __str__(self) -> str:
        return str(self.value)
