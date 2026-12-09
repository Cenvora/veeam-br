from enum import StrEnum


class EColdStorageRetrievalMode(StrEnum):
    AMAZONBULK = "AmazonBulk"
    AMAZONEXPEDITED = "AmazonExpedited"
    AMAZONSTANDARD = "AmazonStandard"
    AZUREHIGHPRIORITY = "AzureHighPriority"
    AZURESTANDARDPRIORITY = "AzureStandardPriority"

    def __str__(self) -> str:
        return str(self.value)
