from enum import StrEnum


class EReplicasFiltersOrderColumn(StrEnum):
    CREATIONTIME = "CreationTime"
    JOBID = "JobId"
    NAME = "Name"
    PLATFORMID = "PlatformId"
    POLICYTAG = "PolicyTag"
    STATE = "State"

    def __str__(self) -> str:
        return str(self.value)
