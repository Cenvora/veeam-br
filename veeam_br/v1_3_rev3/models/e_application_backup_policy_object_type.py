from enum import StrEnum


class EApplicationBackupPolicyObjectType(StrEnum):
    CLUSTER = "Cluster"
    COMPUTERLINUX = "ComputerLinux"
    COMPUTERWINDOWS = "ComputerWindows"
    ORACLEDATABASE = "OracleDatabase"
    ORACLEHOME = "OracleHome"
    PROTECTIONGROUP = "ProtectionGroup"
    SAPDATABASE = "SapDatabase"
    SAPSYSTEM = "SapSystem"
    SQLDATABASE = "SqlDatabase"
    SQLINSTANCE = "SqlInstance"

    def __str__(self) -> str:
        return str(self.value)
