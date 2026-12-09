from enum import StrEnum


class EAwsRepositoryStorageClass(StrEnum):
    INFREQUENTACCESS = "InfrequentAccess"
    S3 = "S3"
    S3GLACIER = "S3Glacier"
    S3GLACIERDEEPARCHIVE = "S3GlacierDeepArchive"

    def __str__(self) -> str:
        return str(self.value)
