from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_entire_vm_restore_mode_type import EEntireVMRestoreModeType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel
    from ..models.restore_proxy_spec import RestoreProxySpec
    from ..models.restore_target_datastores_spec import RestoreTargetDatastoresSpec
    from ..models.restore_target_folder_spec import RestoreTargetFolderSpec
    from ..models.secure_restore_spec import SecureRestoreSpec
    from ..models.vi_restore_target_network_adapter_mapping_model import (
        ViRestoreTargetNetworkAdapterMappingModel,
    )
    from ..models.vi_restore_target_network_spec import ViRestoreTargetNetworkSpec


T = TypeVar("T", bound="EntireViVMCustomizedRestoreSpec")


@_attrs_define
class EntireViVMCustomizedRestoreSpec:
    """Restore to a new location or with different settings. To get the inventory objects, run the [Get All
    Servers](Inventory-Browser#operation/GetAllInventoryHosts) and [Get Inventory Objects](Inventory-
    Browser#operation/GetInventoryObjects) requests.

    Note: `targetNamespace` specifies the VCF Automation namespace in which Veeam Backup & Replication places the
    restored VM. The property must be an inventory object with `platform` set to `VcfAutomation` and `type` set to
    `Namespace`. The property does not depend on `resourcePool`: a namespace is backed by a resource pool, but a
    resource pool is not a namespace, so specifying only the resource pool does not place the VM into a namespace. If
    you omit `targetNamespace`, Veeam Backup & Replication places the restored VM according to `resourcePool` and
    `folder` and does not make the VM a VM Service VM, unless the backed-up VM has its own VM Service identity.

    Note: `networkAdapterMappings` defines the VCF Automation namespace networks to which the network adapters of the
    restored VM are connected, so the property requires `targetNamespace`. For the VMware vSphere part of the restore,
    use the `network` property, which maps source networks. The two properties do not overlap.

        Attributes:
            restore_point_id (UUID): ID of the restore point. To get the ID, run the [Get All Restore Points](Restore-
                Points#operation/GetAllObjectRestorePoints) request.
            type_ (EEntireVMRestoreModeType): Entire VM restore mode.

                | Enum Value | Description |
                |---|---|
                | OriginalLocation | Veeam Backup & Replication will restore the entire VM to the original location. |
                | Customized | Veeam Backup & Replication will restore the entire VM to a new location or to the original
                location with new settings.<br><br>Note: If you do not specify an optional property that defines target settings
                (such as VM name, destination host, resource pool, datastore, folder or network), Veeam Backup & Replication
                will try to use the source settings for that property. |
            restore_proxies (RestoreProxySpec | Unset): Backup proxies for VM data transport.
            secure_restore (SecureRestoreSpec | Unset): Secure restore settings.
            power_up (bool | Unset): If `true`, Veeam Backup & Replication powers on the restored VM on the target host.
            reason (str | Unset): Reason for restoring the VM.
            overwrite (bool | Unset): If `true`, the existing VM with the same name is overwritten.
            destination_host (InventoryObjectModel | Unset): Inventory object properties.
            resource_pool (InventoryObjectModel | Unset): Inventory object properties.
            target_namespace (InventoryObjectModel | Unset): Inventory object properties.
            datastore (RestoreTargetDatastoresSpec | Unset): Destination datastore.

                Note: a storage property of an entire VM restore accepts either a VMware vSphere datastore, datastore cluster or
                storage policy, or a VCF Automation datastore of `targetNamespace`, as returned in the `StoragePolicies`
                hierarchy of the inventory. For a VCF Automation datastore, Veeam Backup & Replication uses the VMware vSphere
                datastore that the `objectId` property references on the vCenter Server that backs the namespace, and places the
                restored VM according to the storage policy under which the datastore is listed. A VCF Automation datastore
                requires `targetNamespace`, and the datastore must belong to that namespace.
            folder (RestoreTargetFolderSpec | Unset): Destination VM folder and the name of the restored VM. Both properties
                are optional and independent: specify `folder` to move the VM, `vmName` to rename the VM, or both. If you omit
                the whole object, the VM keeps the original folder and the original name. If you restore the VM into a VMware
                Cloud Foundation Automation namespace, the namespace defines the placement, so specify only `vmName`.
            network (ViRestoreTargetNetworkSpec | Unset): Networks to which the restored VM will be connected. Mapping rules
                are applied per source network, not per network adapter: every network adapter connected to a source network is
                remapped by the same rule. To get a target network object, run the [Get Inventory Objects](Inventory-
                Browser#operation/GetInventoryObjects) request.
            network_adapter_mappings (list[ViRestoreTargetNetworkAdapterMappingModel] | Unset): Array of rules that connect
                the network adapters of the restored VM to networks of the VCF Automation namespace. You can specify this
                property only together with `targetNamespace`. Each rule remaps a single source network adapter, and you can
                specify a source network adapter only once. The target must be a network that `targetNamespace` publishes
                (`platform: VcfAutomation`, `type: Subnet` or `SubnetSet`, as returned in the `Networks` hierarchy of the
                namespace). A network of another namespace is rejected, because network names are not unique across namespaces.
                Network adapters without a rule are connected to the default network of the namespace.
    """

    restore_point_id: UUID
    type_: EEntireVMRestoreModeType
    restore_proxies: RestoreProxySpec | Unset = UNSET
    secure_restore: SecureRestoreSpec | Unset = UNSET
    power_up: bool | Unset = UNSET
    reason: str | Unset = UNSET
    overwrite: bool | Unset = UNSET
    destination_host: InventoryObjectModel | Unset = UNSET
    resource_pool: InventoryObjectModel | Unset = UNSET
    target_namespace: InventoryObjectModel | Unset = UNSET
    datastore: RestoreTargetDatastoresSpec | Unset = UNSET
    folder: RestoreTargetFolderSpec | Unset = UNSET
    network: ViRestoreTargetNetworkSpec | Unset = UNSET
    network_adapter_mappings: (
        list[ViRestoreTargetNetworkAdapterMappingModel] | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        restore_point_id = str(self.restore_point_id)

        type_ = self.type_.value

        restore_proxies: dict[str, Any] | Unset = UNSET
        if not isinstance(self.restore_proxies, Unset):
            restore_proxies = self.restore_proxies.to_dict()

        secure_restore: dict[str, Any] | Unset = UNSET
        if not isinstance(self.secure_restore, Unset):
            secure_restore = self.secure_restore.to_dict()

        power_up = self.power_up

        reason = self.reason

        overwrite = self.overwrite

        destination_host: dict[str, Any] | Unset = UNSET
        if not isinstance(self.destination_host, Unset):
            destination_host = self.destination_host.to_dict()

        resource_pool: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resource_pool, Unset):
            resource_pool = self.resource_pool.to_dict()

        target_namespace: dict[str, Any] | Unset = UNSET
        if not isinstance(self.target_namespace, Unset):
            target_namespace = self.target_namespace.to_dict()

        datastore: dict[str, Any] | Unset = UNSET
        if not isinstance(self.datastore, Unset):
            datastore = self.datastore.to_dict()

        folder: dict[str, Any] | Unset = UNSET
        if not isinstance(self.folder, Unset):
            folder = self.folder.to_dict()

        network: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.to_dict()

        network_adapter_mappings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.network_adapter_mappings, Unset):
            network_adapter_mappings = []
            for network_adapter_mappings_item_data in self.network_adapter_mappings:
                network_adapter_mappings_item = (
                    network_adapter_mappings_item_data.to_dict()
                )
                network_adapter_mappings.append(network_adapter_mappings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "restorePointId": restore_point_id,
                "type": type_,
            }
        )
        if restore_proxies is not UNSET:
            field_dict["restoreProxies"] = restore_proxies
        if secure_restore is not UNSET:
            field_dict["secureRestore"] = secure_restore
        if power_up is not UNSET:
            field_dict["powerUp"] = power_up
        if reason is not UNSET:
            field_dict["reason"] = reason
        if overwrite is not UNSET:
            field_dict["overwrite"] = overwrite
        if destination_host is not UNSET:
            field_dict["destinationHost"] = destination_host
        if resource_pool is not UNSET:
            field_dict["resourcePool"] = resource_pool
        if target_namespace is not UNSET:
            field_dict["targetNamespace"] = target_namespace
        if datastore is not UNSET:
            field_dict["datastore"] = datastore
        if folder is not UNSET:
            field_dict["folder"] = folder
        if network is not UNSET:
            field_dict["network"] = network
        if network_adapter_mappings is not UNSET:
            field_dict["networkAdapterMappings"] = network_adapter_mappings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inventory_object_model import InventoryObjectModel
        from ..models.restore_proxy_spec import RestoreProxySpec
        from ..models.restore_target_datastores_spec import RestoreTargetDatastoresSpec
        from ..models.restore_target_folder_spec import RestoreTargetFolderSpec
        from ..models.secure_restore_spec import SecureRestoreSpec
        from ..models.vi_restore_target_network_adapter_mapping_model import (
            ViRestoreTargetNetworkAdapterMappingModel,
        )
        from ..models.vi_restore_target_network_spec import ViRestoreTargetNetworkSpec

        d = dict(src_dict)
        restore_point_id = UUID(d.pop("restorePointId"))

        type_ = EEntireVMRestoreModeType(d.pop("type"))

        _restore_proxies = d.pop("restoreProxies", UNSET)
        restore_proxies: RestoreProxySpec | Unset
        if isinstance(_restore_proxies, Unset):
            restore_proxies = UNSET
        else:
            restore_proxies = RestoreProxySpec.from_dict(_restore_proxies)

        _secure_restore = d.pop("secureRestore", UNSET)
        secure_restore: SecureRestoreSpec | Unset
        if isinstance(_secure_restore, Unset):
            secure_restore = UNSET
        else:
            secure_restore = SecureRestoreSpec.from_dict(_secure_restore)

        power_up = d.pop("powerUp", UNSET)

        reason = d.pop("reason", UNSET)

        overwrite = d.pop("overwrite", UNSET)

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

        _datastore = d.pop("datastore", UNSET)
        datastore: RestoreTargetDatastoresSpec | Unset
        if isinstance(_datastore, Unset):
            datastore = UNSET
        else:
            datastore = RestoreTargetDatastoresSpec.from_dict(_datastore)

        _folder = d.pop("folder", UNSET)
        folder: RestoreTargetFolderSpec | Unset
        if isinstance(_folder, Unset):
            folder = UNSET
        else:
            folder = RestoreTargetFolderSpec.from_dict(_folder)

        _network = d.pop("network", UNSET)
        network: ViRestoreTargetNetworkSpec | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = ViRestoreTargetNetworkSpec.from_dict(_network)

        _network_adapter_mappings = d.pop("networkAdapterMappings", UNSET)
        network_adapter_mappings: (
            list[ViRestoreTargetNetworkAdapterMappingModel] | Unset
        ) = UNSET
        if _network_adapter_mappings is not UNSET:
            network_adapter_mappings = []
            for network_adapter_mappings_item_data in _network_adapter_mappings:
                network_adapter_mappings_item = (
                    ViRestoreTargetNetworkAdapterMappingModel.from_dict(
                        network_adapter_mappings_item_data
                    )
                )

                network_adapter_mappings.append(network_adapter_mappings_item)

        entire_vi_vm_customized_restore_spec = cls(
            restore_point_id=restore_point_id,
            type_=type_,
            restore_proxies=restore_proxies,
            secure_restore=secure_restore,
            power_up=power_up,
            reason=reason,
            overwrite=overwrite,
            destination_host=destination_host,
            resource_pool=resource_pool,
            target_namespace=target_namespace,
            datastore=datastore,
            folder=folder,
            network=network,
            network_adapter_mappings=network_adapter_mappings,
        )

        entire_vi_vm_customized_restore_spec.additional_properties = d
        return entire_vi_vm_customized_restore_spec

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
