from enum import StrEnum


class ERepositoryConnectionType(StrEnum):
    DIRECT = "Direct"
    SELECTEDGATEWAY = "SelectedGateway"

    def __str__(self) -> str:
        return str(self.value)
