from enum import StrEnum


class VolumeRestoreHostErrorCode(StrEnum):
    DISKMANAGEMENTSESSIONNOTFOUND = "DiskManagementSessionNotFound"
    DUPLICATERESTORETARGET = "DuplicateRestoreTarget"
    DUPLICATESESSION = "DuplicateSession"
    INVALIDHOSTTYPE = "InvalidHostType"
    LAYOUTNOTMAPPED = "LayoutNotMapped"
    NOMAPPEDVOLUMES = "NoMappedVolumes"
    RECOVERYAPPLIANCEISBUSY = "RecoveryApplianceIsBusy"
    RECOVERYAPPLIANCEISGONE = "RecoveryApplianceIsGone"
    RESTORESESSIONSTARTFAILURE = "RestoreSessionStartFailure"
    SPECVERSIONMISMATCH = "SpecVersionMismatch"

    def __str__(self) -> str:
        return str(self.value)
