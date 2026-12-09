from enum import StrEnum


class EPostgreSQLUserConnectionType(StrEnum):
    CREDENTIALS = "credentials"
    PASSWORDFILE = "passwordFile"
    PEER = "peer"

    def __str__(self) -> str:
        return str(self.value)
