from enum import StrEnum


class EAzureComputeCredentialsDeploymentType(StrEnum):
    MICROSOFTAZURE = "MicrosoftAzure"
    MICROSOFTAZURESTACK = "MicrosoftAzureStack"

    def __str__(self) -> str:
        return str(self.value)
