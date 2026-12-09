from enum import StrEnum


class ELicenseSectionType(StrEnum):
    ALL = "All"
    INSTANCE = "Instance"
    SOCKET = "Socket"

    def __str__(self) -> str:
        return str(self.value)
