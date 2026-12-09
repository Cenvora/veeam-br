from enum import StrEnum


class EFlrAuditItemsFiltersOrderColumn(StrEnum):
    INITIATORNAME = "InitiatorName"
    ITEMTYPE = "ItemType"
    JOBNAME = "JobName"
    NAME = "Name"
    RESTOREFINISHTIME = "RestoreFinishTime"
    RESTORESESSIONID = "RestoreSessionId"
    RESTORESTARTTIME = "RestoreStartTime"
    RESTORESTATUS = "RestoreStatus"
    SIZE = "Size"
    SOURCEPATH = "SourcePath"
    TARGETHOST = "TargetHost"
    TARGETNAME = "TargetName"
    TARGETPATH = "TargetPath"

    def __str__(self) -> str:
        return str(self.value)
