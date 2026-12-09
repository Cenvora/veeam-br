from enum import StrEnum


class EPostgreSQLUserConnectionType(StrEnum):
    CREDENTIALS = "Credentials"
    PASSWORDFILE = "PasswordFile"
    PEER = "Peer"

    def __str__(self) -> str:
        return str(self.value)
