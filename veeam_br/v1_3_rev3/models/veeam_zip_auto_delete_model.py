from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_veeam_zip_retention_period_type import EVeeamZipRetentionPeriodType
from ..types import UNSET, Unset

T = TypeVar("T", bound="VeeamZipAutoDeleteModel")


@_attrs_define
class VeeamZipAutoDeleteModel:
    """Auto-deletion (retention) settings for a VeeamZIP backup.

    Attributes:
        is_enabled (bool): If `true`, Veeam Backup & Replication automatically deletes the resulting VeeamZIP backup
            after the specified retention period.
        count (int | Unset): Length of the retention period. Required if `isEnabled` is `true`.
        period_type (EVeeamZipRetentionPeriodType | Unset): Time unit of the VeeamZIP auto-deletion period.
    """

    is_enabled: bool
    count: int | Unset = UNSET
    period_type: EVeeamZipRetentionPeriodType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        is_enabled = self.is_enabled

        count = self.count

        period_type: str | Unset = UNSET
        if not isinstance(self.period_type, Unset):
            period_type = self.period_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "isEnabled": is_enabled,
            }
        )
        if count is not UNSET:
            field_dict["count"] = count
        if period_type is not UNSET:
            field_dict["periodType"] = period_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        is_enabled = d.pop("isEnabled")

        count = d.pop("count", UNSET)

        _period_type = d.pop("periodType", UNSET)
        period_type: EVeeamZipRetentionPeriodType | Unset
        if isinstance(_period_type, Unset):
            period_type = UNSET
        else:
            period_type = EVeeamZipRetentionPeriodType(_period_type)

        veeam_zip_auto_delete_model = cls(
            is_enabled=is_enabled,
            count=count,
            period_type=period_type,
        )

        veeam_zip_auto_delete_model.additional_properties = d
        return veeam_zip_auto_delete_model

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
