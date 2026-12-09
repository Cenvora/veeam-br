from enum import StrEnum


class EJobDataTransferModel(StrEnum):
    DIRECT = "Direct"
    WANACCELERATOR = "WANAccelerator"

    def __str__(self) -> str:
        return str(self.value)
