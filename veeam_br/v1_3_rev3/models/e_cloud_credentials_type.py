from enum import StrEnum


class ECloudCredentialsType(StrEnum):
    AMAZON = "Amazon"
    AZURECOMPUTE = "AzureCompute"
    AZURESTORAGE = "AzureStorage"
    AZURESTORAGEENTRAID = "AzureStorageEntraId"
    GOOGLE = "Google"
    GOOGLESERVICE = "GoogleService"
    OCI = "Oci"

    def __str__(self) -> str:
        return str(self.value)
