from enum import StrEnum


class ECloudCredentialsType(StrEnum):
    AMAZON = "Amazon"
    AZURECOMPUTE = "AzureCompute"
    AZURESTORAGE = "AzureStorage"
    GOOGLE = "Google"
    GOOGLESERVICE = "GoogleService"

    def __str__(self) -> str:
        return str(self.value)
