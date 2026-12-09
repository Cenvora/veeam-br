from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_managed_server_type import EManagedServerType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ManagedServerScopeItemModel")


@_attrs_define
class ManagedServerScopeItemModel:
    """Managed server scope item. You can add only Microsoft Windows and Linux managed servers to the scope, and each
    managed server only once. The `managedServerType` property is optional in a request: Veeam Backup & Replication
    detects the type from the managed server. If you specify a type that does not match the actual type, the request
    fails. The response does not contain `managedServerType` for server types that this API version does not describe.

        Attributes:
            managed_server_id (UUID): Managed server ID. To get the ID, run the [Get All Servers](Managed-
                Servers#operation/GetAllManagedServers) request.
            managed_server_name (str | Unset): Managed server name.
            managed_server_type (EManagedServerType | Unset): Type of the server.
    """

    managed_server_id: UUID
    managed_server_name: str | Unset = UNSET
    managed_server_type: EManagedServerType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        managed_server_id = str(self.managed_server_id)

        managed_server_name = self.managed_server_name

        managed_server_type: str | Unset = UNSET
        if not isinstance(self.managed_server_type, Unset):
            managed_server_type = self.managed_server_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "managedServerId": managed_server_id,
            }
        )
        if managed_server_name is not UNSET:
            field_dict["managedServerName"] = managed_server_name
        if managed_server_type is not UNSET:
            field_dict["managedServerType"] = managed_server_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        managed_server_id = UUID(d.pop("managedServerId"))

        managed_server_name = d.pop("managedServerName", UNSET)

        _managed_server_type = d.pop("managedServerType", UNSET)
        managed_server_type: EManagedServerType | Unset
        if isinstance(_managed_server_type, Unset):
            managed_server_type = UNSET
        else:
            managed_server_type = EManagedServerType(_managed_server_type)

        managed_server_scope_item_model = cls(
            managed_server_id=managed_server_id,
            managed_server_name=managed_server_name,
            managed_server_type=managed_server_type,
        )

        managed_server_scope_item_model.additional_properties = d
        return managed_server_scope_item_model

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
