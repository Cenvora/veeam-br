from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel


T = TypeVar("T", bound="FlrStagingHostSpec")


@_attrs_define
class FlrStagingHostSpec:
    """Settings of the staging ESXi host for file-level restore from a storage snapshot restore point. If you omit
    `resourcePool` and `vmFolder`, Veeam Backup & Replication uses the default settings of the host.

        Attributes:
            host_id (UUID): ID of the ESXi host where the staging VM is registered for the duration of the file restore
                session. To get the ID, run the [Get All Servers](Managed-Servers#operation/GetAllManagedServers) request. To
                include ESXi hosts managed by vCenter Server, set the `includeNestedHosts` parameter to `true`.
            resource_pool (InventoryObjectModel | Unset): Inventory object properties.
            vm_folder (InventoryObjectModel | Unset): Inventory object properties.
    """

    host_id: UUID
    resource_pool: InventoryObjectModel | Unset = UNSET
    vm_folder: InventoryObjectModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        host_id = str(self.host_id)

        resource_pool: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resource_pool, Unset):
            resource_pool = self.resource_pool.to_dict()

        vm_folder: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vm_folder, Unset):
            vm_folder = self.vm_folder.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hostId": host_id,
            }
        )
        if resource_pool is not UNSET:
            field_dict["resourcePool"] = resource_pool
        if vm_folder is not UNSET:
            field_dict["vmFolder"] = vm_folder

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.inventory_object_model import InventoryObjectModel

        d = dict(src_dict)
        host_id = UUID(d.pop("hostId"))

        _resource_pool = d.pop("resourcePool", UNSET)
        resource_pool: InventoryObjectModel | Unset
        if isinstance(_resource_pool, Unset):
            resource_pool = UNSET
        else:
            resource_pool = InventoryObjectModel.from_dict(_resource_pool)

        _vm_folder = d.pop("vmFolder", UNSET)
        vm_folder: InventoryObjectModel | Unset
        if isinstance(_vm_folder, Unset):
            vm_folder = UNSET
        else:
            vm_folder = InventoryObjectModel.from_dict(_vm_folder)

        flr_staging_host_spec = cls(
            host_id=host_id,
            resource_pool=resource_pool,
            vm_folder=vm_folder,
        )

        flr_staging_host_spec.additional_properties = d
        return flr_staging_host_spec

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
