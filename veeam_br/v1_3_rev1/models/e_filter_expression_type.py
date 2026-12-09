from enum import StrEnum


class EFilterExpressionType(StrEnum):
    GROUPEXPRESSION = "GroupExpression"
    PREDICATEEXPRESSION = "PredicateExpression"

    def __str__(self) -> str:
        return str(self.value)
