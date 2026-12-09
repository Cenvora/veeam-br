from enum import StrEnum


class EVeeamZipDestinationType(StrEnum):
    FOLDER = "Folder"
    REPOSITORY = "Repository"

    def __str__(self) -> str:
        return str(self.value)
