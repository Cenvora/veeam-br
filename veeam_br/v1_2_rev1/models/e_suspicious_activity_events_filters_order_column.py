from enum import StrEnum


class ESuspiciousActivityEventsFiltersOrderColumn(StrEnum):
    BACKUPOBJECTID = "BackupObjectId"
    CREATEDBY = "CreatedBy"
    DETECTIONTIMEUTC = "DetectionTimeUtc"
    ENGINE = "Engine"
    SEVERITY = "Severity"
    SOURCE = "Source"
    STATE = "State"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
