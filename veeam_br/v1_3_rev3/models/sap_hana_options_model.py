from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SapHanaOptionsModel")


@_attrs_define
class SapHanaOptionsModel:
    """SAP HANA settings for the policy.

    Attributes:
        parallel_channels_count (int): Number of parallel data channels.
        use_custom_prefix (bool): If `true`, a custom backup file name prefix is used.
        custom_prefix_format (str | Unset): Custom backup file name prefix format.
        throttle_backup_activities_enabled (bool | Unset): If `true`, backup activities are throttled when the system is
            busy: the plug-in process starts with low priority to reduce the load on the database server.
    """

    parallel_channels_count: int
    use_custom_prefix: bool
    custom_prefix_format: str | Unset = UNSET
    throttle_backup_activities_enabled: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        parallel_channels_count = self.parallel_channels_count

        use_custom_prefix = self.use_custom_prefix

        custom_prefix_format = self.custom_prefix_format

        throttle_backup_activities_enabled = self.throttle_backup_activities_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "parallelChannelsCount": parallel_channels_count,
                "useCustomPrefix": use_custom_prefix,
            }
        )
        if custom_prefix_format is not UNSET:
            field_dict["customPrefixFormat"] = custom_prefix_format
        if throttle_backup_activities_enabled is not UNSET:
            field_dict["throttleBackupActivitiesEnabled"] = (
                throttle_backup_activities_enabled
            )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        parallel_channels_count = d.pop("parallelChannelsCount")

        use_custom_prefix = d.pop("useCustomPrefix")

        custom_prefix_format = d.pop("customPrefixFormat", UNSET)

        throttle_backup_activities_enabled = d.pop(
            "throttleBackupActivitiesEnabled", UNSET
        )

        sap_hana_options_model = cls(
            parallel_channels_count=parallel_channels_count,
            use_custom_prefix=use_custom_prefix,
            custom_prefix_format=custom_prefix_format,
            throttle_backup_activities_enabled=throttle_backup_activities_enabled,
        )

        sap_hana_options_model.additional_properties = d
        return sap_hana_options_model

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
