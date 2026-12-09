from enum import StrEnum


class EHaCertificateFileFormatType(StrEnum):
    PEM = "Pem"

    def __str__(self) -> str:
        return str(self.value)
