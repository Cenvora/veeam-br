from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ActiveDirectoryForestsFilters")


@_attrs_define
class ActiveDirectoryForestsFilters:
    """Filters for Active Directory forests.

    Attributes:
        skip (int | Unset): Number of Active Directory forests to skip.
        limit (int | Unset): Maximum number of Active Directory forests to return.
        order_asc (bool | Unset): If `true`, sorts Active Directory forests in ascending order by the `rootDomainFqdn`
            property.
        name_filter (str | Unset): Filters Active Directory forests by the `nameFilter` pattern. The pattern can match
            the `rootDomainFqdn` property. To substitute one or more characters, use the asterisk (*) character at the
            beginning, at the end or both.
    """

    skip: int | Unset = UNSET
    limit: int | Unset = UNSET
    order_asc: bool | Unset = UNSET
    name_filter: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skip = self.skip

        limit = self.limit

        order_asc = self.order_asc

        name_filter = self.name_filter

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if skip is not UNSET:
            field_dict["skip"] = skip
        if limit is not UNSET:
            field_dict["limit"] = limit
        if order_asc is not UNSET:
            field_dict["orderAsc"] = order_asc
        if name_filter is not UNSET:
            field_dict["nameFilter"] = name_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        order_asc = d.pop("orderAsc", UNSET)

        name_filter = d.pop("nameFilter", UNSET)

        active_directory_forests_filters = cls(
            skip=skip,
            limit=limit,
            order_asc=order_asc,
            name_filter=name_filter,
        )

        active_directory_forests_filters.additional_properties = d
        return active_directory_forests_filters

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
