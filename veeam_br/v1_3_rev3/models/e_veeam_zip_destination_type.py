from enum import Enum


class EVeeamZipDestinationType(str, Enum):
    FOLDER = "Folder"
    REPOSITORY = "Repository"

    def __str__(self) -> str:
        return str(self.value)
