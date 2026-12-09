from enum import StrEnum


class EBestPracticesFiltersOrderColumn(StrEnum):
    BESTPRACTICE = "BestPractice"
    GROUP = "Group"
    STATUS = "Status"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
