from enum import StrEnum


class ERepositoryImmutabilityMode(StrEnum):
    REPOSITORYSETTINGS = "RepositorySettings"
    RETENTIONSETTINGS = "RetentionSettings"

    def __str__(self) -> str:
        return str(self.value)
