from enum import StrEnum


class ELicenseReportFormat(StrEnum):
    HTML = "Html"
    JSON = "Json"
    PDF = "Pdf"

    def __str__(self) -> str:
        return str(self.value)
