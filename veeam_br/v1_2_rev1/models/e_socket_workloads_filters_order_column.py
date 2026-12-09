from enum import StrEnum


class ESocketWorkloadsFiltersOrderColumn(StrEnum):
    CORESNUMBER = "CoresNumber"
    HOSTID = "HostId"
    HOSTNAME = "HostName"
    NAME = "Name"
    SOCKETSNUMBER = "SocketsNumber"
    TYPE = "Type"

    def __str__(self) -> str:
        return str(self.value)
