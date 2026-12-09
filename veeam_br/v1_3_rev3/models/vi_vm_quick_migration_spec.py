from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel
    from ..models.vi_vm_quick_migration_datastores_spec import (
        ViVMQuickMigrationDatastoresSpec,
    )


T = TypeVar("T", bound="ViVMQuickMigrationSpec")


@_attrs_define
class ViVMQuickMigrationSpec:
    """Migration settings.

    Note: `targetNamespace` specifies the VCF Automation namespace into which Veeam Backup & Replication imports the
    migrated VM. The property must be an inventory object with `platform` set to `VcfAutomation` and `type` set to
    `Namespace`. The property does not depend on `resourcePool`: a namespace is backed by a resource pool, but a
    resource pool is not a namespace, so specifying only the resource pool does not request a namespace. If you omit
    `targetNamespace`, Veeam Backup & Replication takes the namespace from `resourcePool`. If the resource pool backs no
    namespace, the operation is an ordinary VMware vSphere migration. Specify the namespace object as the inventory
    returns it: `objectId` contains the VCF Automation CCI ID of the namespace, and `urn` identifies the VCF Automation
    server that publishes the namespace. A namespace ID is unique only within one VCF Automation server, so Veeam Backup
    & Replication rejects a URN that does not identify a server.

    Note: `storagePolicy` specifies the storage policy for the migrated VM and must be an inventory object of the
    `StoragePolicy` type: a VMware vSphere policy or a policy of `targetNamespace`. The policy applies to the VM and to
    each of its disks. If you omit the property, Veeam Backup & Replication uses the storage policy of the selected
    `datastore`. If you migrate the VM into `targetNamespace`, the policy must be one of the policies of the namespace.

        Attributes:
            destination_host (InventoryObjectModel | Unset): Inventory object properties.
            resource_pool (InventoryObjectModel | Unset): Inventory object properties.
            target_namespace (InventoryObjectModel | Unset): Inventory object properties.
            folder (InventoryObjectModel | Unset): Inventory object properties.
            datastore (ViVMQuickMigrationDatastoresSpec | Unset): Destination datastore.

                Note: a storage property of a quick migration accepts either a VMware vSphere datastore, datastore cluster or
                storage policy, or a VCF Automation datastore of `targetNamespace`, as returned in the `StoragePolicies`
                hierarchy of the inventory. For a VCF Automation datastore, Veeam Backup & Replication uses the VMware vSphere
                datastore that the `objectId` property references on the vCenter Server that backs the namespace, and places the
                migrated VM according to the storage policy under which the datastore is listed. A VCF Automation datastore
                requires `targetNamespace`, and the datastore must belong to that namespace.
            storage_policy (InventoryObjectModel | Unset): Inventory object properties.
            source_proxy_ids (list[UUID] | Unset): Array of source backup proxies. To get the IDs, run the [Get All
                Proxies](Proxies#operation/GetAllProxies) request.
            target_proxy_ids (list[UUID] | Unset): Array of target backup proxies. To get the IDs, run the [Get All
                Proxies](Proxies#operation/GetAllProxies) request.
            veeam_qm_enabled (bool | Unset): If `true`, the Veeam Quick Migration mechanism is used. Otherwise, Veeam Backup
                & Replication will use VMware vMotion for migration.
            delete_source_vms_files (bool | Unset): If `true`, Veeam Backup & Replication will delete source VM files upon
                successful migration.
    """

    destination_host: InventoryObjectModel | Unset = UNSET
    resource_pool: InventoryObjectModel | Unset = UNSET
    target_namespace: InventoryObjectModel | Unset = UNSET
    folder: InventoryObjectModel | Unset = UNSET
    datastore: ViVMQuickMigrationDatastoresSpec | Unset = UNSET
    storage_policy: InventoryObjectModel | Unset = UNSET
    source_proxy_ids: list[UUID] | Unset = UNSET
    target_proxy_ids: list[UUID] | Unset = UNSET
    veeam_qm_enabled: bool | Unset = UNSET
    delete_source_vms_files: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        destination_host: dict[str, Any] | Unset = UNSET
        if not isinstance(self.destination_host, Unset):
            destination_host = self.destination_host.to_dict()

        resource_pool: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resource_pool, Unset):
            resource_pool = self.resource_pool.to_dict()

        target_namespace: dict[str, Any] | Unset = UNSET
        if not isinstance(self.target_namespace, Unset):
            target_namespace = self.target_namespace.to_dict()

        folder: dict[str, Any] | Unset = UNSET
        if not isinstance(self.folder, Unset):
            folder = self.folder.to_dict()

        datastore: dict[str, Any] | Unset = UNSET
        if not isinstance(self.datastore, Unset):
            datastore = self.datastore.to_dict()

        storage_policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.storage_policy, Unset):
            storage_policy = self.storage_policy.to_dict()

        source_proxy_ids: list[str] | Unset = UNSET
        if not isinstance(self.source_proxy_ids, Unset):
            source_proxy_ids = []
            for source_proxy_ids_item_data in self.source_proxy_ids:
                source_proxy_ids_item = str(source_proxy_ids_item_data)
                source_proxy_ids.append(source_proxy_ids_item)

        target_proxy_ids: list[str] | Unset = UNSET
        if not isinstance(self.target_proxy_ids, Unset):
            target_proxy_ids = []
            for target_proxy_ids_item_data in self.target_proxy_ids:
                target_proxy_ids_item = str(target_proxy_ids_item_data)
                target_proxy_ids.append(target_proxy_ids_item)

        veeam_qm_enabled = self.veeam_qm_enabled

        delete_source_vms_files = self.delete_source_vms_files

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if destination_host is not UNSET:
            field_dict["destinationHost"] = destination_host
        if resource_pool is not UNSET:
            field_dict["resourcePool"] = resource_pool
        if target_namespace is not UNSET:
            field_dict["targetNamespace"] = target_namespace
        if folder is not UNSET:
            field_dict["folder"] = folder
        if datastore is not UNSET:
            field_dict["datastore"] = datastore
        if storage_policy is not UNSET:
            field_dict["storagePolicy"] = storage_policy
        if source_proxy_ids is not UNSET:
            field_dict["sourceProxyIds"] = source_proxy_ids
        if target_proxy_ids is not UNSET:
            field_dict["targetProxyIds"] = target_proxy_ids
        if veeam_qm_enabled is not UNSET:
            field_dict["VeeamQMEnabled"] = veeam_qm_enabled
        if delete_source_vms_files is not UNSET:
            field_dict["DeleteSourceVmsFiles"] = delete_source_vms_files

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inventory_object_model import InventoryObjectModel
        from ..models.vi_vm_quick_migration_datastores_spec import (
            ViVMQuickMigrationDatastoresSpec,
        )

        d = dict(src_dict)
        _destination_host = d.pop("destinationHost", UNSET)
        destination_host: InventoryObjectModel | Unset
        if isinstance(_destination_host, Unset):
            destination_host = UNSET
        else:
            destination_host = InventoryObjectModel.from_dict(_destination_host)

        _resource_pool = d.pop("resourcePool", UNSET)
        resource_pool: InventoryObjectModel | Unset
        if isinstance(_resource_pool, Unset):
            resource_pool = UNSET
        else:
            resource_pool = InventoryObjectModel.from_dict(_resource_pool)

        _target_namespace = d.pop("targetNamespace", UNSET)
        target_namespace: InventoryObjectModel | Unset
        if isinstance(_target_namespace, Unset):
            target_namespace = UNSET
        else:
            target_namespace = InventoryObjectModel.from_dict(_target_namespace)

        _folder = d.pop("folder", UNSET)
        folder: InventoryObjectModel | Unset
        if isinstance(_folder, Unset):
            folder = UNSET
        else:
            folder = InventoryObjectModel.from_dict(_folder)

        _datastore = d.pop("datastore", UNSET)
        datastore: ViVMQuickMigrationDatastoresSpec | Unset
        if isinstance(_datastore, Unset):
            datastore = UNSET
        else:
            datastore = ViVMQuickMigrationDatastoresSpec.from_dict(_datastore)

        _storage_policy = d.pop("storagePolicy", UNSET)
        storage_policy: InventoryObjectModel | Unset
        if isinstance(_storage_policy, Unset):
            storage_policy = UNSET
        else:
            storage_policy = InventoryObjectModel.from_dict(_storage_policy)

        _source_proxy_ids = d.pop("sourceProxyIds", UNSET)
        source_proxy_ids: list[UUID] | Unset = UNSET
        if _source_proxy_ids is not UNSET:
            source_proxy_ids = []
            for source_proxy_ids_item_data in _source_proxy_ids:
                source_proxy_ids_item = UUID(source_proxy_ids_item_data)

                source_proxy_ids.append(source_proxy_ids_item)

        _target_proxy_ids = d.pop("targetProxyIds", UNSET)
        target_proxy_ids: list[UUID] | Unset = UNSET
        if _target_proxy_ids is not UNSET:
            target_proxy_ids = []
            for target_proxy_ids_item_data in _target_proxy_ids:
                target_proxy_ids_item = UUID(target_proxy_ids_item_data)

                target_proxy_ids.append(target_proxy_ids_item)

        veeam_qm_enabled = d.pop("VeeamQMEnabled", UNSET)

        delete_source_vms_files = d.pop("DeleteSourceVmsFiles", UNSET)

        vi_vm_quick_migration_spec = cls(
            destination_host=destination_host,
            resource_pool=resource_pool,
            target_namespace=target_namespace,
            folder=folder,
            datastore=datastore,
            storage_policy=storage_policy,
            source_proxy_ids=source_proxy_ids,
            target_proxy_ids=target_proxy_ids,
            veeam_qm_enabled=veeam_qm_enabled,
            delete_source_vms_files=delete_source_vms_files,
        )

        vi_vm_quick_migration_spec.additional_properties = d
        return vi_vm_quick_migration_spec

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
