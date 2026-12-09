from enum import StrEnum


class ERepositoryAccessType(StrEnum):
    ALLOWALL = "AllowAll"
    ALLOWEXPLICIT = "AllowExplicit"
    DENYALL = "DenyAll"

    def __str__(self) -> str:
        return str(self.value)
