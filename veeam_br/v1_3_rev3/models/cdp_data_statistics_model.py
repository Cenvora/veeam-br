from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpDataStatisticsModel")


@_attrs_define
class CdpDataStatisticsModel:
    """Amount of data processed by CDP sync sessions.

    Attributes:
        protected_size (int | None | Unset): Total size of protected disks, in bytes.
        read_size (int | None | Unset): Amount of data read from the source datastore over the long-term reporting
            period, in bytes.
        transferred_size (int | None | Unset): Amount of data transferred to the target over the long-term reporting
            period, in bytes.
    """

    protected_size: int | None | Unset = UNSET
    read_size: int | None | Unset = UNSET
    transferred_size: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        protected_size: int | None | Unset
        if isinstance(self.protected_size, Unset):
            protected_size = UNSET
        else:
            protected_size = self.protected_size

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
        if protected_size is not UNSET:
            field_dict["protectedSize"] = protected_size
        if read_size is not UNSET:
            field_dict["readSize"] = read_size
        if transferred_size is not UNSET:
            field_dict["transferredSize"] = transferred_size

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_protected_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        protected_size = _parse_protected_size(d.pop("protectedSize", UNSET))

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

        cdp_data_statistics_model = cls(
            protected_size=protected_size,
            read_size=read_size,
            transferred_size=transferred_size,
        )

        cdp_data_statistics_model.additional_properties = d
        return cdp_data_statistics_model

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
