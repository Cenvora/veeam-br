from enum import Enum


class EBackupJobSecondaryDestinationType(str, Enum):
    PUBLICPLUGIN = "PublicPlugin"
    SANPLUGIN = "SANPlugin"

    def __str__(self) -> str:
        return str(self.value)
