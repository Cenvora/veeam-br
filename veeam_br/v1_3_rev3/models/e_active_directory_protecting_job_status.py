from enum import StrEnum


class EActiveDirectoryProtectingJobStatus(StrEnum):
    INCLUDED = "Included"
    INCLUDEDWITHOUTAPPLICATIONAWAREPROCESSING = (
        "IncludedWithoutApplicationAwareProcessing"
    )

    def __str__(self) -> str:
        return str(self.value)
