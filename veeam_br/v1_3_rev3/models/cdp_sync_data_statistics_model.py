from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpSyncDataStatisticsModel")


@_attrs_define
class CdpSyncDataStatisticsModel:
    """Amount of data processed by a single CDP sync session over the long-term reporting period.

    Attributes:
        avg_size (int | None | Unset): Average amount of data processed by a sync session, in bytes.
        max_size (int | None | Unset): Maximum amount of data processed by a sync session, in bytes.
    """

    avg_size: int | None | Unset = UNSET
    max_size: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        avg_size: int | None | Unset
        if isinstance(self.avg_size, Unset):
            avg_size = UNSET
        else:
            avg_size = self.avg_size

        max_size: int | None | Unset
        if isinstance(self.max_size, Unset):
            max_size = UNSET
        else:
            max_size = self.max_size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if avg_size is not UNSET:
            field_dict["avgSize"] = avg_size
        if max_size is not UNSET:
            field_dict["maxSize"] = max_size

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_avg_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        avg_size = _parse_avg_size(d.pop("avgSize", UNSET))

        def _parse_max_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_size = _parse_max_size(d.pop("maxSize", UNSET))

        cdp_sync_data_statistics_model = cls(
            avg_size=avg_size,
            max_size=max_size,
        )

        cdp_sync_data_statistics_model.additional_properties = d
        return cdp_sync_data_statistics_model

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
