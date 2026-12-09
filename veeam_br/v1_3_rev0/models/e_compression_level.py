from enum import StrEnum


class ECompressionLevel(StrEnum):
    AUTO = "Auto"
    DEDUPFRIENDLY = "DedupFriendly"
    EXTREME = "Extreme"
    HIGH = "High"
    NONE = "None"
    OPTIMAL = "Optimal"

    def __str__(self) -> str:
        return str(self.value)
