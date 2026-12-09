from enum import StrEnum


class EBackupJobSecondaryDestinationType(StrEnum):
    PUBLICPLUGIN = "PublicPlugin"
    SANPLUGIN = "SANPlugin"

    def __str__(self) -> str:
        return str(self.value)
