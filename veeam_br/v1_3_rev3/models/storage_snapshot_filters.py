from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_storage_snapshot_filters_order_column import (
    EStorageSnapshotFiltersOrderColumn,
)
from ..models.e_storage_snapshot_type import EStorageSnapshotType
from ..types import UNSET, Unset

T = TypeVar("T", bound="StorageSnapshotFilters")


@_attrs_define
class StorageSnapshotFilters:
    """Filters for storage snapshots.

    Attributes:
        skip (int | Unset): Number of storage snapshots to skip.
        limit (int | Unset): Maximum number of storage snapshots to return.
        order_column (EStorageSnapshotFiltersOrderColumn | Unset): Sorts storage snapshots by one of the snapshot
            parameters.
        order_asc (bool | Unset): If `true`, sorts storage snapshots in ascending order by the `orderColumn` parameter.
        name_filter (list[str] | Unset): Filters storage snapshots by the `nameFilter` pattern. The pattern can match
            the snapshot name. To substitute one or more characters, use the asterisk (*) character at the beginning, at the
            end or both.
        volume_id_filter (list[UUID] | Unset): Filters storage snapshots by the ID of the parent storage volume.
        type_filter (list[EStorageSnapshotType] | Unset): Filters storage snapshots by snapshot type. If you do not
            specify the filter, the response contains snapshots of all types.
    """

    skip: int | Unset = UNSET
    limit: int | Unset = UNSET
    order_column: EStorageSnapshotFiltersOrderColumn | Unset = UNSET
    order_asc: bool | Unset = UNSET
    name_filter: list[str] | Unset = UNSET
    volume_id_filter: list[UUID] | Unset = UNSET
    type_filter: list[EStorageSnapshotType] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skip = self.skip

        limit = self.limit

        order_column: str | Unset = UNSET
        if not isinstance(self.order_column, Unset):
            order_column = self.order_column.value

        order_asc = self.order_asc

        name_filter: list[str] | Unset = UNSET
        if not isinstance(self.name_filter, Unset):
            name_filter = self.name_filter

        volume_id_filter: list[str] | Unset = UNSET
        if not isinstance(self.volume_id_filter, Unset):
            volume_id_filter = []
            for volume_id_filter_item_data in self.volume_id_filter:
                volume_id_filter_item = str(volume_id_filter_item_data)
                volume_id_filter.append(volume_id_filter_item)

        type_filter: list[str] | Unset = UNSET
        if not isinstance(self.type_filter, Unset):
            type_filter = []
            for type_filter_item_data in self.type_filter:
                type_filter_item = type_filter_item_data.value
                type_filter.append(type_filter_item)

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
        if volume_id_filter is not UNSET:
            field_dict["volumeIdFilter"] = volume_id_filter
        if type_filter is not UNSET:
            field_dict["typeFilter"] = type_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        _order_column = d.pop("orderColumn", UNSET)
        order_column: EStorageSnapshotFiltersOrderColumn | Unset
        if isinstance(_order_column, Unset):
            order_column = UNSET
        else:
            order_column = EStorageSnapshotFiltersOrderColumn(_order_column)

        order_asc = d.pop("orderAsc", UNSET)

        name_filter = cast(list[str], d.pop("nameFilter", UNSET))

        _volume_id_filter = d.pop("volumeIdFilter", UNSET)
        volume_id_filter: list[UUID] | Unset = UNSET
        if _volume_id_filter is not UNSET:
            volume_id_filter = []
            for volume_id_filter_item_data in _volume_id_filter:
                volume_id_filter_item = UUID(volume_id_filter_item_data)

                volume_id_filter.append(volume_id_filter_item)

        _type_filter = d.pop("typeFilter", UNSET)
        type_filter: list[EStorageSnapshotType] | Unset = UNSET
        if _type_filter is not UNSET:
            type_filter = []
            for type_filter_item_data in _type_filter:
                type_filter_item = EStorageSnapshotType(type_filter_item_data)

                type_filter.append(type_filter_item)

        storage_snapshot_filters = cls(
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            volume_id_filter=volume_id_filter,
            type_filter=type_filter,
        )

        storage_snapshot_filters.additional_properties = d
        return storage_snapshot_filters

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
