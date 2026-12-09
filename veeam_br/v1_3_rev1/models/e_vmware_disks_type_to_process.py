from enum import StrEnum


class EVmwareDisksTypeToProcess(StrEnum):
    ALLDISKS = "AllDisks"
    SELECTEDDISKS = "SelectedDisks"
    SYSTEMONLY = "SystemOnly"

    def __str__(self) -> str:
        return str(self.value)
