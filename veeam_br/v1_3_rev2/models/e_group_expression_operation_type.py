from enum import StrEnum


class EGroupExpressionOperationType(StrEnum):
    AND = "And"
    NOT = "Not"
    OR = "Or"

    def __str__(self) -> str:
        return str(self.value)
