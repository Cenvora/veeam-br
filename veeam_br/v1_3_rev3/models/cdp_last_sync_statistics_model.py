from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpLastSyncStatisticsModel")


@_attrs_define
class CdpLastSyncStatisticsModel:
    """Statistics of the latest CDP sync session.

    Attributes:
        duration_ms (int | None | Unset): Duration of the latest sync session, in milliseconds.
        read_size (int | None | Unset): Amount of data read from the source datastore during the latest sync session, in
            bytes.
        transferred_size (int | None | Unset): Amount of data transferred to the target during the latest sync session,
            in bytes.
    """

    duration_ms: int | None | Unset = UNSET
    read_size: int | None | Unset = UNSET
    transferred_size: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        duration_ms: int | None | Unset
        if isinstance(self.duration_ms, Unset):
            duration_ms = UNSET
        else:
            duration_ms = self.duration_ms

        read_size: int | None | Unset
        if isinstance(self.read_size, Unset):
            read_size = UNSET
        else:
            read_size = self.read_size

        transferred_size: int | None | Unset
        if isinstance(self.transferred_size, Unset):
            transferred_size = UNSET
        else:
            transferred_size = self.transferred_size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if duration_ms is not UNSET:
            field_dict["durationMs"] = duration_ms
        if read_size is not UNSET:
            field_dict["readSize"] = read_size
        if transferred_size is not UNSET:
            field_dict["transferredSize"] = transferred_size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_duration_ms(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_ms = _parse_duration_ms(d.pop("durationMs", UNSET))

        def _parse_read_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        read_size = _parse_read_size(d.pop("readSize", UNSET))

        def _parse_transferred_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        transferred_size = _parse_transferred_size(d.pop("transferredSize", UNSET))

        cdp_last_sync_statistics_model = cls(
            duration_ms=duration_ms,
            read_size=read_size,
            transferred_size=transferred_size,
        )

        cdp_last_sync_statistics_model.additional_properties = d
        return cdp_last_sync_statistics_model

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
