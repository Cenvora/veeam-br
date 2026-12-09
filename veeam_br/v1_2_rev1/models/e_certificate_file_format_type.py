from enum import StrEnum


class ECertificateFileFormatType(StrEnum):
    PFX = "pfx"

    def __str__(self) -> str:
        return str(self.value)
