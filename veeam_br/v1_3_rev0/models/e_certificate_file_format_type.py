from enum import StrEnum


class ECertificateFileFormatType(StrEnum):
    PEM = "pem"
    PFX = "pfx"

    def __str__(self) -> str:
        return str(self.value)
