from enum import StrEnum


class EIndividualComputerConnectionType(StrEnum):
    CERTIFICATE = "Certificate"
    PERMANENTCREDENTIALS = "PermanentCredentials"
    SINGLEUSECREDENTIALS = "SingleUseCredentials"

    def __str__(self) -> str:
        return str(self.value)
