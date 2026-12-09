from enum import Enum


class ECloudCredentialsType(str, Enum):
    AMAZON = "Amazon"
    AZURECOMPUTE = "AzureCompute"
    AZURESTORAGE = "AzureStorage"
    AZURESTORAGEENTRAID = "AzureStorageEntraId"
    GOOGLE = "Google"
    GOOGLESERVICE = "GoogleService"
    OCI = "Oci"

    def __str__(self) -> str:
        return str(self.value)
