from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ActiveDirectoryForestSlaRetentionTierSpec")


@_attrs_define
class ActiveDirectoryForestSlaRetentionTierSpec:
    """Required retention for one tier. Veeam Backup & Replication checks the tier only if `isEnabled` is `true`. If you
    disable the tier, Veeam Backup & Replication keeps the `backups` value.

        Attributes:
            is_enabled (bool): If `true`, Veeam Backup & Replication checks the retention tier. If you omit the property,
                Veeam Backup & Replication treats it as `false` and does not check the tier.
            backups (int | None | Unset): Minimum number of restore points a protecting job must keep on this tier. Required
                if `isEnabled` is `true`.
    """

    is_enabled: bool
    backups: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_enabled = self.is_enabled

        backups: int | None | Unset
        if isinstance(self.backups, Unset):
            backups = UNSET
        else:
            backups = self.backups

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "isEnabled": is_enabled,
            }
        )
        if backups is not UNSET:
            field_dict["backups"] = backups

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        is_enabled = d.pop("isEnabled")

        def _parse_backups(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        backups = _parse_backups(d.pop("backups", UNSET))

        active_directory_forest_sla_retention_tier_spec = cls(
            is_enabled=is_enabled,
            backups=backups,
        )

        active_directory_forest_sla_retention_tier_spec.additional_properties = d
        return active_directory_forest_sla_retention_tier_spec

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
