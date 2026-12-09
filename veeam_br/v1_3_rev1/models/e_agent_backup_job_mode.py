from enum import StrEnum


class EAgentBackupJobMode(StrEnum):
    ENTIRECOMPUTER = "EntireComputer"
    FILELEVEL = "FileLevel"
    VOLUMES = "Volumes"

    def __str__(self) -> str:
        return str(self.value)
