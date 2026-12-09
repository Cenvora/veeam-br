from enum import StrEnum


class EEntraIdTenantRestoreSessionLogStyle(StrEnum):
    BOLD = "Bold"
    GRAY = "Gray"
    NONE = "None"
    TAIL = "Tail"

    def __str__(self) -> str:
        return str(self.value)
