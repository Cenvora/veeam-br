from enum import StrEnum


class EAntivirusScanType(StrEnum):
    ANTIVIRUS = "Antivirus"
    YARA = "Yara"

    def __str__(self) -> str:
        return str(self.value)
