from enum import StrEnum


class EJobWorkload(StrEnum):
    APPLICATION = "application"
    CLOUDVM = "cloudVm"
    FILE = "file"
    SERVER = "server"
    VM = "vm"
    WORKSTATION = "workstation"

    def __str__(self) -> str:
        return str(self.value)
