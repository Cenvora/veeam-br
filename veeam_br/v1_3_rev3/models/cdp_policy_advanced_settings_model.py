from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cdp_policy_notification_settings_model import (
        CdpPolicyNotificationSettingsModel,
    )


T = TypeVar("T", bound="CdpPolicyAdvancedSettingsModel")


@_attrs_define
class CdpPolicyAdvancedSettingsModel:
    """Advanced settings for a CDP policy.

    Attributes:
        notifications (CdpPolicyNotificationSettingsModel | Unset): Notification settings for a CDP policy.
    """

    notifications: CdpPolicyNotificationSettingsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        notifications: dict[str, Any] | Unset = UNSET
        if not isinstance(self.notifications, Unset):
            notifications = self.notifications.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if notifications is not UNSET:
            field_dict["notifications"] = notifications

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cdp_policy_notification_settings_model import (
            CdpPolicyNotificationSettingsModel,
        )

        d = dict(src_dict)
        _notifications = d.pop("notifications", UNSET)
        notifications: CdpPolicyNotificationSettingsModel | Unset
        if isinstance(_notifications, Unset):
            notifications = UNSET
        else:
            notifications = CdpPolicyNotificationSettingsModel.from_dict(_notifications)

        cdp_policy_advanced_settings_model = cls(
            notifications=notifications,
        )

        cdp_policy_advanced_settings_model.additional_properties = d
        return cdp_policy_advanced_settings_model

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
