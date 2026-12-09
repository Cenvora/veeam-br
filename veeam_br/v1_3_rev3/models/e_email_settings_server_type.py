from enum import StrEnum


class EEmailSettingsServerType(StrEnum):
    GMAIL = "Gmail"
    MS365 = "MS365"
    SMTP = "SMTP"

    def __str__(self) -> str:
        return str(self.value)
