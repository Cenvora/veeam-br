from enum import StrEnum


class PreInstalledAgentsProtectionGroupPackageSpecFormat(StrEnum):
    TAR = "Tar"
    ZIP = "Zip"

    def __str__(self) -> str:
        return str(self.value)
