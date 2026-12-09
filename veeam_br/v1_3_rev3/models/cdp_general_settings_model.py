from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_application_settings_vss import EApplicationSettingsVSS
from ..models.e_transaction_logs_settings import ETransactionLogsSettings
from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpGeneralSettingsModel")


@_attrs_define
class CdpGeneralSettingsModel:
    """General application-aware processing settings.

    Attributes:
        application_settings (EApplicationSettingsVSS): Behavior scenario for application-aware processing.
        transaction_logs (ETransactionLogsSettings): Transaction logs settings that define whether copy-only backups
            must be created, or transaction logs for Microsoft Exchange, Microsoft SQL and Oracle VMs must be processed.

            | Enum Value | Description |
            |---|---|
            | Process | Transaction logs are processed. Specify Microsoft SQL Server transaction log settings for Microsoft
            SQL Server VMs and Oracle archived log settings for Oracle VMs. |
            | CopyOnly | Copy-only backups are created. |
        use_persistent_guest_agent (bool | Unset): If `true`, the persistent guest agent is used.
    """

    application_settings: EApplicationSettingsVSS
    transaction_logs: ETransactionLogsSettings
    use_persistent_guest_agent: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        application_settings = self.application_settings.value

        transaction_logs = self.transaction_logs.value

        use_persistent_guest_agent = self.use_persistent_guest_agent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "applicationSettings": application_settings,
                "transactionLogs": transaction_logs,
            }
        )
        if use_persistent_guest_agent is not UNSET:
            field_dict["usePersistentGuestAgent"] = use_persistent_guest_agent

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        application_settings = EApplicationSettingsVSS(d.pop("applicationSettings"))

        transaction_logs = ETransactionLogsSettings(d.pop("transactionLogs"))

        use_persistent_guest_agent = d.pop("usePersistentGuestAgent", UNSET)

        cdp_general_settings_model = cls(
            application_settings=application_settings,
            transaction_logs=transaction_logs,
            use_persistent_guest_agent=use_persistent_guest_agent,
        )

        cdp_general_settings_model.additional_properties = d
        return cdp_general_settings_model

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
