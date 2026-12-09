from enum import StrEnum


class ENodeExporterAuthType(StrEnum):
    NONE = "None"
    USERNAMEPASSWORD = "UsernamePassword"

    def __str__(self) -> str:
        return str(self.value)
