from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_storage_host_filters_order_column import EStorageHostFiltersOrderColumn
from ..types import UNSET, Unset

T = TypeVar("T", bound="StorageHostFilters")


@_attrs_define
class StorageHostFilters:
    """Filters for storage hosts.

    Attributes:
        skip (int | Unset): Number of storage hosts to skip.
        limit (int | Unset): Maximum number of storage hosts to return.
        order_column (EStorageHostFiltersOrderColumn | Unset): Sorts storage hosts by one of the storage host
            parameters.
        order_asc (bool | Unset): If `true`, sorts storage hosts in ascending order by the `orderColumn` parameter.
        name_filter (str | Unset): Filters storage hosts by the `nameFilter` pattern. The pattern matches the storage
            host name. To substitute one or more characters, use the asterisk (*) character at the beginning, at the end or
            both.
        storage_plugin_id_filter (list[UUID] | Unset): Filters storage hosts by storage plug-in ID. Specify the public
            ID of the Universal Storage API plug-in.
    """

    skip: int | Unset = UNSET
    limit: int | Unset = UNSET
    order_column: EStorageHostFiltersOrderColumn | Unset = UNSET
    order_asc: bool | Unset = UNSET
    name_filter: str | Unset = UNSET
    storage_plugin_id_filter: list[UUID] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skip = self.skip

        limit = self.limit

        order_column: str | Unset = UNSET
        if not isinstance(self.order_column, Unset):
            order_column = self.order_column.value

        order_asc = self.order_asc

        name_filter = self.name_filter

        storage_plugin_id_filter: list[str] | Unset = UNSET
        if not isinstance(self.storage_plugin_id_filter, Unset):
            storage_plugin_id_filter = []
            for storage_plugin_id_filter_item_data in self.storage_plugin_id_filter:
                storage_plugin_id_filter_item = str(storage_plugin_id_filter_item_data)
                storage_plugin_id_filter.append(storage_plugin_id_filter_item)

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
        if storage_plugin_id_filter is not UNSET:
            field_dict["storagePluginIdFilter"] = storage_plugin_id_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        _order_column = d.pop("orderColumn", UNSET)
        order_column: EStorageHostFiltersOrderColumn | Unset
        if isinstance(_order_column, Unset):
            order_column = UNSET
        else:
            order_column = EStorageHostFiltersOrderColumn(_order_column)

        order_asc = d.pop("orderAsc", UNSET)

        name_filter = d.pop("nameFilter", UNSET)

        _storage_plugin_id_filter = d.pop("storagePluginIdFilter", UNSET)
        storage_plugin_id_filter: list[UUID] | Unset = UNSET
        if _storage_plugin_id_filter is not UNSET:
            storage_plugin_id_filter = []
            for storage_plugin_id_filter_item_data in _storage_plugin_id_filter:
                storage_plugin_id_filter_item = UUID(storage_plugin_id_filter_item_data)

                storage_plugin_id_filter.append(storage_plugin_id_filter_item)

        storage_host_filters = cls(
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            storage_plugin_id_filter=storage_plugin_id_filter,
        )

        storage_host_filters.additional_properties = d
        return storage_host_filters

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
