from enum import Enum


class EBestPracticesFiltersOrderColumn(str, Enum):
    BESTPRACTICE = "BestPractice"
    GROUP = "Group"
    STATUS = "Status"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
