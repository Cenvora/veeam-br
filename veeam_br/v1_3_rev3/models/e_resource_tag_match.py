from enum import Enum


class EResourceTagMatch(str, Enum):
    ANY = "Any"
    EQUALS = "Equals"
    STARTSWITH = "StartsWith"

    def __str__(self) -> str:
        return str(self.value)
