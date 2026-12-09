from enum import StrEnum


class ESuspiciousActivityEventsFiltersOrderColumn(StrEnum):
    BACKUPOBJECTID = "BackupObjectId"
    CREATEDBY = "CreatedBy"
    CREATIONTIMEUTC = "CreationTimeUtc"
    DETAILS = "Details"
    DETECTIONTIMEUTC = "DetectionTimeUtc"
    ENGINE = "Engine"
    MACHINENAME = "MachineName"
    SEVERITY = "Severity"
    SOURCE = "Source"
    STATE = "State"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
