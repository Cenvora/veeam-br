from enum import StrEnum


class EKMSCertificateType(StrEnum):
    CLIENT = "Client"
    SERVER = "Server"

    def __str__(self) -> str:
        return str(self.value)
