from enum import StrEnum


class ESyslogServerProtocol(StrEnum):
    TCP = "Tcp"
    TLS = "Tls"
    UDP = "Udp"

    def __str__(self) -> str:
        return str(self.value)
