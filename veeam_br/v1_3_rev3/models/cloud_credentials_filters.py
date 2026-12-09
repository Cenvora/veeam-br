from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_cloud_credentials_filters_order_column import (
    ECloudCredentialsFiltersOrderColumn,
)
from ..models.e_cloud_credentials_type import ECloudCredentialsType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CloudCredentialsFilters")


@_attrs_define
class CloudCredentialsFilters:
    """Filters for cloud credentials records.

    Attributes:
        skip (int | Unset): Number of cloud credentials records to skip.
        limit (int | Unset): Maximum number of cloud credentials records to return.
        order_column (ECloudCredentialsFiltersOrderColumn | Unset): Sorts cloud credentials by one of the cloud
            credentials parameters.
        order_asc (bool | Unset): If `true`, sorts cloud credentials in ascending order by the `orderColumn` parameter.
        name_filter (str | Unset): Filters cloud credentials by the `nameFilter` pattern. The pattern can match one
            property that depends on the credentials type&#58; `account` for Microsoft Azure storage accounts,
            `connectionName` for Microsoft Azure compute accounts and Oracle Cloud Infrastructure accounts, `accessKey` for
            Amazon and Google Cloud accounts, or `name` for Google Cloud service accounts. To substitute one or more
            characters, use the asterisk (*) character at the beginning, at the end or both.
        include_hidden_creds (bool | Unset): If `true`, the response also includes hidden cloud credentials records,
            which Veeam Backup & Replication creates for internal use. Default: True.
        type_filter (list[ECloudCredentialsType] | Unset): Filters cloud credentials by type. Multiple values may be
            specified to match any of them.
    """

    skip: int | Unset = UNSET
    limit: int | Unset = UNSET
    order_column: ECloudCredentialsFiltersOrderColumn | Unset = UNSET
    order_asc: bool | Unset = UNSET
    name_filter: str | Unset = UNSET
    include_hidden_creds: bool | Unset = True
    type_filter: list[ECloudCredentialsType] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skip = self.skip

        limit = self.limit

        order_column: str | Unset = UNSET
        if not isinstance(self.order_column, Unset):
            order_column = self.order_column.value

        order_asc = self.order_asc

        name_filter = self.name_filter

        include_hidden_creds = self.include_hidden_creds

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
        if include_hidden_creds is not UNSET:
            field_dict["includeHiddenCreds"] = include_hidden_creds
        if type_filter is not UNSET:
            field_dict["typeFilter"] = type_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        _order_column = d.pop("orderColumn", UNSET)
        order_column: ECloudCredentialsFiltersOrderColumn | Unset
        if isinstance(_order_column, Unset):
            order_column = UNSET
        else:
            order_column = ECloudCredentialsFiltersOrderColumn(_order_column)

        order_asc = d.pop("orderAsc", UNSET)

        name_filter = d.pop("nameFilter", UNSET)

        include_hidden_creds = d.pop("includeHiddenCreds", UNSET)

        _type_filter = d.pop("typeFilter", UNSET)
        type_filter: list[ECloudCredentialsType] | Unset = UNSET
        if _type_filter is not UNSET:
            type_filter = []
            for type_filter_item_data in _type_filter:
                type_filter_item = ECloudCredentialsType(type_filter_item_data)

                type_filter.append(type_filter_item)

        cloud_credentials_filters = cls(
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            include_hidden_creds=include_hidden_creds,
            type_filter=type_filter,
        )

        cloud_credentials_filters.additional_properties = d
        return cloud_credentials_filters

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
