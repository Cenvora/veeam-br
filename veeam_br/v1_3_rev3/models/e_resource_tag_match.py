from enum import StrEnum


class EResourceTagMatch(StrEnum):
    ANY = "Any"
    EQUALS = "Equals"
    STARTSWITH = "StartsWith"

    def __str__(self) -> str:
        return str(self.value)
