from enum import StrEnum


class EStorageMountServerType(StrEnum):
    LINUX = "Linux"
    WINDOWS = "Windows"

    def __str__(self) -> str:
        return str(self.value)
