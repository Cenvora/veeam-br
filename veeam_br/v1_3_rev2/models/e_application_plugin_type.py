from enum import StrEnum


class EApplicationPluginType(StrEnum):
    MSSQL = "MSSQL"
    ORACLERMAN = "OracleRMAN"
    SAPHANA = "SAPHANA"
    SAPONORACLE = "SAPOnOracle"

    def __str__(self) -> str:
        return str(self.value)
