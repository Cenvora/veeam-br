from enum import StrEnum


class EAmazonS3GlacierStorageClass(StrEnum):
    DEEPARCHIVE = "DeepArchive"
    FLEXIBLERETRIEVAL = "FlexibleRetrieval"
    INSTANTRETRIEVAL = "InstantRetrieval"

    def __str__(self) -> str:
        return str(self.value)
