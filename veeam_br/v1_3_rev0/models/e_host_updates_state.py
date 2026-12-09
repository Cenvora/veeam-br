from enum import StrEnum


class EHostUpdatesState(StrEnum):
    AVAILABLE = "Available"
    CHECKINPROGRESS = "CheckInProgress"
    CHECKUPDATESFAILED = "CheckUpdatesFailed"
    INSTALLING = "Installing"
    LASTINSTALLFAILED = "LastInstallFailed"
    NOTAVAILABLE = "NotAvailable"
    OUTOFDATE = "OutOfDate"

    def __str__(self) -> str:
        return str(self.value)
