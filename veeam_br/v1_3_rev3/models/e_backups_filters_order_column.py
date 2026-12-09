from enum import StrEnum


class EBackupsFiltersOrderColumn(StrEnum):
    CREATIONTIME = "CreationTime"
    JOBID = "JobId"
    NAME = "Name"
    PLATFORMID = "PlatformId"
    POLICYTAG = "PolicyTag"

    def __str__(self) -> str:
        return str(self.value)
