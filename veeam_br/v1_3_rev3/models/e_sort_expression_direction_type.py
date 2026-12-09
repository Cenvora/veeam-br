from enum import StrEnum


class ESortExpressionDirectionType(StrEnum):
    ASCENDING = "Ascending"
    DESCENDING = "Descending"

    def __str__(self) -> str:
        return str(self.value)
