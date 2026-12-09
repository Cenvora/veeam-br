from enum import StrEnum


class EUnstructuredDataServerType(StrEnum):
    AMAZONS3 = "AmazonS3"
    AZUREBLOB = "AzureBlob"
    AZUREDATALAKE = "AzureDataLake"
    FILESERVER = "FileServer"
    NASFILER = "NASFiler"
    NFSSHARE = "NFSShare"
    S3COMPATIBLE = "S3Compatible"
    SANNFSSHARE = "SANNFSShare"
    SANSMBSHARE = "SANSMBShare"
    SMBSHARE = "SMBShare"

    def __str__(self) -> str:
        return str(self.value)
