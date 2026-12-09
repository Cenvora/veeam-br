from enum import StrEnum


class EResourceTagValuesOrderColumn(StrEnum):
    KEY = "Key"
    VALUE = "Value"

    def __str__(self) -> str:
        return str(self.value)
