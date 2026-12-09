from enum import Enum


class EAmazonS3GlacierStorageClass(str, Enum):
    DEEPARCHIVE = "DeepArchive"
    FLEXIBLERETRIEVAL = "FlexibleRetrieval"
    INSTANTRETRIEVAL = "InstantRetrieval"

    def __str__(self) -> str:
        return str(self.value)
