from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.managed_server_scope_item_model import ManagedServerScopeItemModel


T = TypeVar("T", bound="ManagedServerScopeModel")


@_attrs_define
class ManagedServerScopeModel:
    """Managed server scope.

    Attributes:
        all_managed_servers (bool): If `true`, the role can use all Microsoft Windows and Linux servers added to the
            backup infrastructure. If `false`, access is restricted to the servers listed in the `managedServers` property.
        managed_servers (list[ManagedServerScopeItemModel] | Unset): Managed servers that the role can use, for example,
            as backup proxies or mount servers. Required if `allManagedServers` is `false`. If `allManagedServers` is
            `true`, Veeam Backup & Replication ignores this property. To restrict the role to the backup server only, which
            every role can use, specify an empty array. If you omit the property, the request fails.
    """

    all_managed_servers: bool
    managed_servers: list[ManagedServerScopeItemModel] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        all_managed_servers = self.all_managed_servers

        managed_servers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.managed_servers, Unset):
            managed_servers = []
            for managed_servers_item_data in self.managed_servers:
                managed_servers_item = managed_servers_item_data.to_dict()
                managed_servers.append(managed_servers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "allManagedServers": all_managed_servers,
            }
        )
        if managed_servers is not UNSET:
            field_dict["managedServers"] = managed_servers

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.managed_server_scope_item_model import ManagedServerScopeItemModel

        d = dict(src_dict)
        all_managed_servers = d.pop("allManagedServers")

        _managed_servers = d.pop("managedServers", UNSET)
        managed_servers: list[ManagedServerScopeItemModel] | Unset = UNSET
        if _managed_servers is not UNSET:
            managed_servers = []
            for managed_servers_item_data in _managed_servers:
                managed_servers_item = ManagedServerScopeItemModel.from_dict(
                    managed_servers_item_data
                )

                managed_servers.append(managed_servers_item)

        managed_server_scope_model = cls(
            all_managed_servers=all_managed_servers,
            managed_servers=managed_servers,
        )

        managed_server_scope_model.additional_properties = d
        return managed_server_scope_model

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
