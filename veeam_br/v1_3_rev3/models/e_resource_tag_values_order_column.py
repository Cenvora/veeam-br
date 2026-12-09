from enum import Enum


class EResourceTagValuesOrderColumn(str, Enum):
    KEY = "Key"
    VALUE = "Value"

    def __str__(self) -> str:
        return str(self.value)
