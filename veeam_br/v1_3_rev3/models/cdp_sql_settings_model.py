from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_cdp_sql_logs_processing import ECdpSQLLogsProcessing
from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpSQLSettingsModel")


@_attrs_define
class CdpSQLSettingsModel:
    """Microsoft SQL Server application processing settings.

    Attributes:
        use_guest_credentials (bool): If `true`, Veeam Backup & Replication uses the credentials specified in the guest
            processing settings. If `false`, Veeam Backup & Replication uses the credentials specified in `credentialsId`.
        credentials_id (UUID | Unset): ID of the credentials record used to connect to Microsoft SQL Server if
            `useGuestCredentials` is `false`. Specify a Microsoft Windows account that has the sysadmin role on Microsoft
            SQL Server. If `useSqlAuthentication` is `true`, specify a Microsoft SQL Server account. To get the ID, run the
            [Get All Credentials](Credentials#operation/GetAllCreds) request.
        use_sql_authentication (bool | Unset): If `true`, Microsoft SQL Server authentication is used instead of
            Microsoft Windows authentication.
        logs_processing (ECdpSQLLogsProcessing | Unset): Microsoft SQL Server transaction log processing mode of the CDP
            policy.

            | Enum Value | Description |
            |---|---|
            | Truncate | Transaction logs are truncated. |
            | NeverTruncate | Transaction logs are not truncated. |
    """

    use_guest_credentials: bool
    credentials_id: UUID | Unset = UNSET
    use_sql_authentication: bool | Unset = UNSET
    logs_processing: ECdpSQLLogsProcessing | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        use_guest_credentials = self.use_guest_credentials

        credentials_id: str | Unset = UNSET
        if not isinstance(self.credentials_id, Unset):
            credentials_id = str(self.credentials_id)

        use_sql_authentication = self.use_sql_authentication

        logs_processing: str | Unset = UNSET
        if not isinstance(self.logs_processing, Unset):
            logs_processing = self.logs_processing.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "useGuestCredentials": use_guest_credentials,
            }
        )
        if credentials_id is not UNSET:
            field_dict["credentialsId"] = credentials_id
        if use_sql_authentication is not UNSET:
            field_dict["useSqlAuthentication"] = use_sql_authentication
        if logs_processing is not UNSET:
            field_dict["logsProcessing"] = logs_processing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        use_guest_credentials = d.pop("useGuestCredentials")

        _credentials_id = d.pop("credentialsId", UNSET)
        credentials_id: UUID | Unset
        if isinstance(_credentials_id, Unset):
            credentials_id = UNSET
        else:
            credentials_id = UUID(_credentials_id)

        use_sql_authentication = d.pop("useSqlAuthentication", UNSET)

        _logs_processing = d.pop("logsProcessing", UNSET)
        logs_processing: ECdpSQLLogsProcessing | Unset
        if isinstance(_logs_processing, Unset):
            logs_processing = UNSET
        else:
            logs_processing = ECdpSQLLogsProcessing(_logs_processing)

        cdp_sql_settings_model = cls(
            use_guest_credentials=use_guest_credentials,
            credentials_id=credentials_id,
            use_sql_authentication=use_sql_authentication,
            logs_processing=logs_processing,
        )

        cdp_sql_settings_model.additional_properties = d
        return cdp_sql_settings_model

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
