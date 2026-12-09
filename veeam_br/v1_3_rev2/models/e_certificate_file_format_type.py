from enum import StrEnum


class ECertificateFileFormatType(StrEnum):
    PEM = "Pem"
    PFX = "Pfx"

    def __str__(self) -> str:
        return str(self.value)
