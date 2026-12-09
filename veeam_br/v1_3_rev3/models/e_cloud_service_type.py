from enum import StrEnum


class ECloudServiceType(StrEnum):
    AMAZONEC2 = "AmazonEC2"
    AMAZONS3 = "AmazonS3"
    AMAZONSNOWBALLEDGE = "AmazonSnowballEdge"
    AZUREBLOB = "AzureBlob"
    AZURECOMPUTE = "AzureCompute"
    AZUREDATABOX = "AzureDataBox"
    GOOGLECLOUD = "GoogleCloud"
    GOOGLECOMPUTE = "GoogleCompute"
    IBMCLOUD = "IBMCloud"
    S3COMPATIBLE = "S3Compatible"
    VEEAMDATACLOUDVAULT = "VeeamDataCloudVault"
    VEEAMDATACLOUDVAULTARCHIVE = "VeeamDataCloudVaultArchive"
    WASABICLOUD = "WasabiCloud"

    def __str__(self) -> str:
        return str(self.value)
