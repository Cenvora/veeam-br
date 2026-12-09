from enum import StrEnum


class EAuthenticationType(StrEnum):
    PASSWORD = "Password"
    SSHKEY = "SshKey"

    def __str__(self) -> str:
        return str(self.value)
