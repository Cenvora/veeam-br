from enum import Enum


class EActiveDirectoryProtectingJobStatus(str, Enum):
    INCLUDED = "Included"
    INCLUDEDWITHOUTAPPLICATIONAWAREPROCESSING = "IncludedWithoutApplicationAwareProcessing"

    def __str__(self) -> str:
        return str(self.value)
