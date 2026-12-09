from enum import StrEnum


class EGuestOSFamily(StrEnum):
    LINUX = "Linux"
    OTHER = "Other"
    UNKNOWN = "Unknown"
    WINDOWS = "Windows"

    def __str__(self) -> str:
        return str(self.value)
