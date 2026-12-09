from enum import StrEnum


class EDetectionEngine(StrEnum):
    EXTERNAL = "External"
    VEEAMTHREATHUNTER = "VeeamThreatHunter"

    def __str__(self) -> str:
        return str(self.value)
