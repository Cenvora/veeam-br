from enum import StrEnum


class EManagedServerType(StrEnum):
    CLOUDDIRECTORHOST = "CloudDirectorHost"
    LINUXHOST = "LinuxHost"
    VIHOST = "ViHost"
    WINDOWSHOST = "WindowsHost"

    def __str__(self) -> str:
        return str(self.value)
