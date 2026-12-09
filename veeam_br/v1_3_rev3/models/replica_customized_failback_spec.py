from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_replica_failback_type import EReplicaFailbackType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel
    from ..models.replica_failback_mode_spec import ReplicaFailbackModeSpec
    from ..models.replica_failback_network_mapping_model import (
        ReplicaFailbackNetworkMappingModel,
    )
    from ..models.replica_failback_target_datastore_spec import (
        ReplicaFailbackTargetDatastoreSpec,
    )
    from ..models.replica_failback_target_folder_spec import (
        ReplicaFailbackTargetFolderSpec,
    )


T = TypeVar("T", bound="ReplicaCustomizedFailbackSpec")


@_attrs_define
class ReplicaCustomizedFailbackSpec:
    """Settings for failback of replicas to a customized location. To get inventory objects, run the [Get Inventory
    Objects](Inventory-Browser#operation/GetInventoryObjects) request.

        Attributes:
            type_ (EReplicaFailbackType): Failback type.

                | Enum Value | Description |
                |---|---|
                | OriginalLocation | Failback to the original VM that resides in the original location. |
                | OriginalVM | Failback to the original VM that was restored to a different location. |
                | Customized | Failback to a custom location. |
            destination_host (InventoryObjectModel | Unset): Inventory object properties.
            vm_name (str | Unset): Name for the recovered VM. If not specified, Veeam Backup & Replication uses the original
                VM name.
            resource_pool (InventoryObjectModel | Unset): Inventory object properties.
            datastore (list[ReplicaFailbackTargetDatastoreSpec] | Unset): Datastore where configuration files and disk files
                of the recovered VM will be stored. To get a datastore object, run the [Get Inventory Objects](Inventory-
                Browser#operation/GetInventoryObjects) request.
            folder (ReplicaFailbackTargetFolderSpec | Unset): Target folder settings.
            network (list[ReplicaFailbackNetworkMappingModel] | Unset): Network mapping rules. To get a network object, run
                the [Get Inventory Objects](Inventory-Browser#operation/GetInventoryObjects) request.
            failback_mode (ReplicaFailbackModeSpec | Unset): Failback mode.
    """

    type_: EReplicaFailbackType
    destination_host: InventoryObjectModel | Unset = UNSET
    vm_name: str | Unset = UNSET
    resource_pool: InventoryObjectModel | Unset = UNSET
    datastore: list[ReplicaFailbackTargetDatastoreSpec] | Unset = UNSET
    folder: ReplicaFailbackTargetFolderSpec | Unset = UNSET
    network: list[ReplicaFailbackNetworkMappingModel] | Unset = UNSET
    failback_mode: ReplicaFailbackModeSpec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        destination_host: dict[str, Any] | Unset = UNSET
        if not isinstance(self.destination_host, Unset):
            destination_host = self.destination_host.to_dict()

        vm_name = self.vm_name

        resource_pool: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resource_pool, Unset):
            resource_pool = self.resource_pool.to_dict()

        datastore: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.datastore, Unset):
            datastore = []
            for datastore_item_data in self.datastore:
                datastore_item = datastore_item_data.to_dict()
                datastore.append(datastore_item)

        folder: dict[str, Any] | Unset = UNSET
        if not isinstance(self.folder, Unset):
            folder = self.folder.to_dict()

        network: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = []
            for network_item_data in self.network:
                network_item = network_item_data.to_dict()
                network.append(network_item)

        failback_mode: dict[str, Any] | Unset = UNSET
        if not isinstance(self.failback_mode, Unset):
            failback_mode = self.failback_mode.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if destination_host is not UNSET:
            field_dict["destinationHost"] = destination_host
        if vm_name is not UNSET:
            field_dict["vmName"] = vm_name
        if resource_pool is not UNSET:
            field_dict["resourcePool"] = resource_pool
        if datastore is not UNSET:
            field_dict["datastore"] = datastore
        if folder is not UNSET:
            field_dict["folder"] = folder
        if network is not UNSET:
            field_dict["network"] = network
        if failback_mode is not UNSET:
            field_dict["failbackMode"] = failback_mode

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inventory_object_model import InventoryObjectModel
        from ..models.replica_failback_mode_spec import ReplicaFailbackModeSpec
        from ..models.replica_failback_network_mapping_model import (
            ReplicaFailbackNetworkMappingModel,
        )
        from ..models.replica_failback_target_datastore_spec import (
            ReplicaFailbackTargetDatastoreSpec,
        )
        from ..models.replica_failback_target_folder_spec import (
            ReplicaFailbackTargetFolderSpec,
        )

        d = dict(src_dict)
        type_ = EReplicaFailbackType(d.pop("type"))

        _destination_host = d.pop("destinationHost", UNSET)
        destination_host: InventoryObjectModel | Unset
        if isinstance(_destination_host, Unset):
            destination_host = UNSET
        else:
            destination_host = InventoryObjectModel.from_dict(_destination_host)

        vm_name = d.pop("vmName", UNSET)

        _resource_pool = d.pop("resourcePool", UNSET)
        resource_pool: InventoryObjectModel | Unset
        if isinstance(_resource_pool, Unset):
            resource_pool = UNSET
        else:
            resource_pool = InventoryObjectModel.from_dict(_resource_pool)

        _datastore = d.pop("datastore", UNSET)
        datastore: list[ReplicaFailbackTargetDatastoreSpec] | Unset = UNSET
        if _datastore is not UNSET:
            datastore = []
            for datastore_item_data in _datastore:
                datastore_item = ReplicaFailbackTargetDatastoreSpec.from_dict(
                    datastore_item_data
                )

                datastore.append(datastore_item)

        _folder = d.pop("folder", UNSET)
        folder: ReplicaFailbackTargetFolderSpec | Unset
        if isinstance(_folder, Unset):
            folder = UNSET
        else:
            folder = ReplicaFailbackTargetFolderSpec.from_dict(_folder)

        _network = d.pop("network", UNSET)
        network: list[ReplicaFailbackNetworkMappingModel] | Unset = UNSET
        if _network is not UNSET:
            network = []
            for network_item_data in _network:
                network_item = ReplicaFailbackNetworkMappingModel.from_dict(
                    network_item_data
                )

                network.append(network_item)

        _failback_mode = d.pop("failbackMode", UNSET)
        failback_mode: ReplicaFailbackModeSpec | Unset
        if isinstance(_failback_mode, Unset):
            failback_mode = UNSET
        else:
            failback_mode = ReplicaFailbackModeSpec.from_dict(_failback_mode)

        replica_customized_failback_spec = cls(
            type_=type_,
            destination_host=destination_host,
            vm_name=vm_name,
            resource_pool=resource_pool,
            datastore=datastore,
            folder=folder,
            network=network,
            failback_mode=failback_mode,
        )

        replica_customized_failback_spec.additional_properties = d
        return replica_customized_failback_spec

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
