from enum import StrEnum


class EFlrItemStateType(StrEnum):
    CHANGED = "Changed"
    COMPARING = "Comparing"
    DELETED = "Deleted"
    FAILEDTOCOMPARE = "FailedToCompare"
    NOTAVALIABLE = "NotAvaliable"
    UNCHANGED = "Unchanged"

    def __str__(self) -> str:
        return str(self.value)
