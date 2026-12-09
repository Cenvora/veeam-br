from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_inventory_permission_scope import EInventoryPermissionScope
from ..types import UNSET, Unset

T = TypeVar("T", bound="UnstructuredDataServerStartBrowseFilters")


@_attrs_define
class UnstructuredDataServerStartBrowseFilters:
    """Filters for browsing an unstructured data server.

    Attributes:
        permission_scope (EInventoryPermissionScope | Unset): Inventory permission scope.
    """

    permission_scope: EInventoryPermissionScope | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        permission_scope: str | Unset = UNSET
        if not isinstance(self.permission_scope, Unset):
            permission_scope = self.permission_scope.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if permission_scope is not UNSET:
            field_dict["permissionScope"] = permission_scope

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _permission_scope = d.pop("permissionScope", UNSET)
        permission_scope: EInventoryPermissionScope | Unset
        if isinstance(_permission_scope, Unset):
            permission_scope = UNSET
        else:
            permission_scope = EInventoryPermissionScope(_permission_scope)

        unstructured_data_server_start_browse_filters = cls(
            permission_scope=permission_scope,
        )

        unstructured_data_server_start_browse_filters.additional_properties = d
        return unstructured_data_server_start_browse_filters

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
