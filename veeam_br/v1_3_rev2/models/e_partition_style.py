from enum import StrEnum


class EPartitionStyle(StrEnum):
    GPT = "Gpt"
    MBR = "Mbr"
    RAW = "Raw"

    def __str__(self) -> str:
        return str(self.value)
