from enum import StrEnum


class EFlrItemStateType(StrEnum):
    CHANGED = "Changed"
    COMPARING = "Comparing"
    DELETED = "Deleted"
    FAILEDTOCOMPARE = "FailedToCompare"
    NOTAVAILABLE = "NotAvailable"
    UNCHANGED = "Unchanged"

    def __str__(self) -> str:
        return str(self.value)
