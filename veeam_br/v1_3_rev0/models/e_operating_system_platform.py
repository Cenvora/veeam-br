from enum import StrEnum


class EOperatingSystemPlatform(StrEnum):
    UNKNOWN = "Unknown"
    X64 = "X64"
    X86 = "X86"

    def __str__(self) -> str:
        return str(self.value)
