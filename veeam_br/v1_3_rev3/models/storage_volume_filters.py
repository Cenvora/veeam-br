from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_storage_volume_filters_order_column import (
    EStorageVolumeFiltersOrderColumn,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="StorageVolumeFilters")


@_attrs_define
class StorageVolumeFilters:
    """Filters for storage volumes.

    Attributes:
        skip (int | Unset): Number of storage volumes to skip.
        limit (int | Unset): Maximum number of storage volumes to return.
        order_column (EStorageVolumeFiltersOrderColumn | Unset): Sorts storage volumes by one of the volume parameters.
        order_asc (bool | Unset): If `true`, sorts storage volumes in ascending order by the `orderColumn` parameter.
        name_filter (str | Unset): Filters storage volumes by the `nameFilter` pattern. The pattern can match the volume
            name. To substitute one or more characters, use the asterisk (*) character at the beginning, at the end or both.
        host_id_filter (list[UUID] | Unset): Filters storage volumes by the ID of the parent storage host.
    """

    skip: int | Unset = UNSET
    limit: int | Unset = UNSET
    order_column: EStorageVolumeFiltersOrderColumn | Unset = UNSET
    order_asc: bool | Unset = UNSET
    name_filter: str | Unset = UNSET
    host_id_filter: list[UUID] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skip = self.skip

        limit = self.limit

        order_column: str | Unset = UNSET
        if not isinstance(self.order_column, Unset):
            order_column = self.order_column.value

        order_asc = self.order_asc

        name_filter = self.name_filter

        host_id_filter: list[str] | Unset = UNSET
        if not isinstance(self.host_id_filter, Unset):
            host_id_filter = []
            for host_id_filter_item_data in self.host_id_filter:
                host_id_filter_item = str(host_id_filter_item_data)
                host_id_filter.append(host_id_filter_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if skip is not UNSET:
            field_dict["skip"] = skip
        if limit is not UNSET:
            field_dict["limit"] = limit
        if order_column is not UNSET:
            field_dict["orderColumn"] = order_column
        if order_asc is not UNSET:
            field_dict["orderAsc"] = order_asc
        if name_filter is not UNSET:
            field_dict["nameFilter"] = name_filter
        if host_id_filter is not UNSET:
            field_dict["hostIdFilter"] = host_id_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        _order_column = d.pop("orderColumn", UNSET)
        order_column: EStorageVolumeFiltersOrderColumn | Unset
        if isinstance(_order_column, Unset):
            order_column = UNSET
        else:
            order_column = EStorageVolumeFiltersOrderColumn(_order_column)

        order_asc = d.pop("orderAsc", UNSET)

        name_filter = d.pop("nameFilter", UNSET)

        _host_id_filter = d.pop("hostIdFilter", UNSET)
        host_id_filter: list[UUID] | Unset = UNSET
        if _host_id_filter is not UNSET:
            host_id_filter = []
            for host_id_filter_item_data in _host_id_filter:
                host_id_filter_item = UUID(host_id_filter_item_data)

                host_id_filter.append(host_id_filter_item)

        storage_volume_filters = cls(
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            host_id_filter=host_id_filter,
        )

        storage_volume_filters.additional_properties = d
        return storage_volume_filters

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
