from enum import StrEnum


class ELoginGrantType(StrEnum):
    AUTHORIZATION_CODE = "Authorization_code"
    CLIENT_CREDENTIALS = "client_credentials"
    PASSWORD = "Password"
    REFRESH_TOKEN = "Refresh_token"
    VBR_TOKEN = "Vbr_token"

    def __str__(self) -> str:
        return str(self.value)
