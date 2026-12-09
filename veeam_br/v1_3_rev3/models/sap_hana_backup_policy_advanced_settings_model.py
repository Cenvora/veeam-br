from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_backup_policy_notification_settings_model import (
        ApplicationBackupPolicyNotificationSettingsModel,
    )
    from ..models.application_backup_policy_storage_settings_model import (
        ApplicationBackupPolicyStorageSettingsModel,
    )
    from ..models.sap_hana_backup_policy_backup_settings_model import (
        SapHanaBackupPolicyBackupSettingsModel,
    )
    from ..models.sap_hana_options_model import SapHanaOptionsModel


T = TypeVar("T", bound="SapHanaBackupPolicyAdvancedSettingsModel")


@_attrs_define
class SapHanaBackupPolicyAdvancedSettingsModel:
    """SAP HANA application backup policy advanced settings.

    Attributes:
        backup (SapHanaBackupPolicyBackupSettingsModel | Unset): SAP HANA application backup policy backup settings.
        storage_data (ApplicationBackupPolicyStorageSettingsModel | Unset): Advanced storage settings of an application
            backup policy.
        notifications (ApplicationBackupPolicyNotificationSettingsModel | Unset): Notification settings.
        sap_hana (SapHanaOptionsModel | Unset): SAP HANA settings for the policy.
    """

    backup: SapHanaBackupPolicyBackupSettingsModel | Unset = UNSET
    storage_data: ApplicationBackupPolicyStorageSettingsModel | Unset = UNSET
    notifications: ApplicationBackupPolicyNotificationSettingsModel | Unset = UNSET
    sap_hana: SapHanaOptionsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        backup: dict[str, Any] | Unset = UNSET
        if not isinstance(self.backup, Unset):
            backup = self.backup.to_dict()

        storage_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.storage_data, Unset):
            storage_data = self.storage_data.to_dict()

        notifications: dict[str, Any] | Unset = UNSET
        if not isinstance(self.notifications, Unset):
            notifications = self.notifications.to_dict()

        sap_hana: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sap_hana, Unset):
            sap_hana = self.sap_hana.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if backup is not UNSET:
            field_dict["backup"] = backup
        if storage_data is not UNSET:
            field_dict["storageData"] = storage_data
        if notifications is not UNSET:
            field_dict["notifications"] = notifications
        if sap_hana is not UNSET:
            field_dict["sapHana"] = sap_hana

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.application_backup_policy_notification_settings_model import (
            ApplicationBackupPolicyNotificationSettingsModel,
        )
        from ..models.application_backup_policy_storage_settings_model import (
            ApplicationBackupPolicyStorageSettingsModel,
        )
        from ..models.sap_hana_backup_policy_backup_settings_model import (
            SapHanaBackupPolicyBackupSettingsModel,
        )
        from ..models.sap_hana_options_model import SapHanaOptionsModel

        d = dict(src_dict)
        _backup = d.pop("backup", UNSET)
        backup: SapHanaBackupPolicyBackupSettingsModel | Unset
        if isinstance(_backup, Unset):
            backup = UNSET
        else:
            backup = SapHanaBackupPolicyBackupSettingsModel.from_dict(_backup)

        _storage_data = d.pop("storageData", UNSET)
        storage_data: ApplicationBackupPolicyStorageSettingsModel | Unset
        if isinstance(_storage_data, Unset):
            storage_data = UNSET
        else:
            storage_data = ApplicationBackupPolicyStorageSettingsModel.from_dict(
                _storage_data
            )

        _notifications = d.pop("notifications", UNSET)
        notifications: ApplicationBackupPolicyNotificationSettingsModel | Unset
        if isinstance(_notifications, Unset):
            notifications = UNSET
        else:
            notifications = ApplicationBackupPolicyNotificationSettingsModel.from_dict(
                _notifications
            )

        _sap_hana = d.pop("sapHana", UNSET)
        sap_hana: SapHanaOptionsModel | Unset
        if isinstance(_sap_hana, Unset):
            sap_hana = UNSET
        else:
            sap_hana = SapHanaOptionsModel.from_dict(_sap_hana)

        sap_hana_backup_policy_advanced_settings_model = cls(
            backup=backup,
            storage_data=storage_data,
            notifications=notifications,
            sap_hana=sap_hana,
        )

        sap_hana_backup_policy_advanced_settings_model.additional_properties = d
        return sap_hana_backup_policy_advanced_settings_model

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
