from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_backup_oracle_logs_settings import EBackupOracleLogsSettings
from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpOracleSettingsModel")


@_attrs_define
class CdpOracleSettingsModel:
    """Oracle application processing settings.

    Attributes:
        use_guest_credentials (bool): If `true`, Veeam Backup & Replication uses the credentials specified in the guest
            processing settings. If `false`, Veeam Backup & Replication uses the credentials specified in `credentialsId`.
        archive_logs (EBackupOracleLogsSettings): Type of archived logs processing.
        credentials_id (UUID | Unset): ID of the credentials record of an Oracle account that has SYSDBA privileges.
            Veeam Backup & Replication uses the credentials if `useGuestCredentials` is `false`. To get the ID, run the [Get
            All Credentials](Credentials#operation/GetAllCreds) request.
        delete_hours_count (int | Unset): Time period in hours to keep archived logs. Required if `archiveLogs` is
            `DeleteExpiredHours`.
        delete_g_bs_count (int | Unset): Maximum size for archived logs in GB. Required if `archiveLogs` is
            `DeleteExpiredGBs`.
    """

    use_guest_credentials: bool
    archive_logs: EBackupOracleLogsSettings
    credentials_id: UUID | Unset = UNSET
    delete_hours_count: int | Unset = UNSET
    delete_g_bs_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        use_guest_credentials = self.use_guest_credentials

        archive_logs = self.archive_logs.value

        credentials_id: str | Unset = UNSET
        if not isinstance(self.credentials_id, Unset):
            credentials_id = str(self.credentials_id)

        delete_hours_count = self.delete_hours_count

        delete_g_bs_count = self.delete_g_bs_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "useGuestCredentials": use_guest_credentials,
                "archiveLogs": archive_logs,
            }
        )
        if credentials_id is not UNSET:
            field_dict["credentialsId"] = credentials_id
        if delete_hours_count is not UNSET:
            field_dict["deleteHoursCount"] = delete_hours_count
        if delete_g_bs_count is not UNSET:
            field_dict["deleteGBsCount"] = delete_g_bs_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        use_guest_credentials = d.pop("useGuestCredentials")

        archive_logs = EBackupOracleLogsSettings(d.pop("archiveLogs"))

        _credentials_id = d.pop("credentialsId", UNSET)
        credentials_id: UUID | Unset
        if isinstance(_credentials_id, Unset):
            credentials_id = UNSET
        else:
            credentials_id = UUID(_credentials_id)

        delete_hours_count = d.pop("deleteHoursCount", UNSET)

        delete_g_bs_count = d.pop("deleteGBsCount", UNSET)

        cdp_oracle_settings_model = cls(
            use_guest_credentials=use_guest_credentials,
            archive_logs=archive_logs,
            credentials_id=credentials_id,
            delete_hours_count=delete_hours_count,
            delete_g_bs_count=delete_g_bs_count,
        )

        cdp_oracle_settings_model.additional_properties = d
        return cdp_oracle_settings_model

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
