from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel
    from ..models.v_sphere_replica_job_destination_files_mapping_model import (
        VSphereReplicaJobDestinationFilesMappingModel,
    )


T = TypeVar("T", bound="VSphereUniversalCdpDestinationMappingRuleModel")


@_attrs_define
class VSphereUniversalCdpDestinationMappingRuleModel:
    """Placement settings of a replica VM that override the destination settings. Specify only the properties that you want
    to customize for the VM. For omitted properties, Veeam Backup & Replication uses the values specified for the
    destination.

        Attributes:
            vm_object (InventoryObjectModel): Inventory object properties.
            resource_pool (InventoryObjectModel | Unset): Inventory object properties.
            folder (InventoryObjectModel | Unset): Inventory object properties.
            configuration_files_datastore_mapping (InventoryObjectModel | Unset): Inventory object properties.
            disk_files_mapping (list[VSphereReplicaJobDestinationFilesMappingModel] | Unset): Datastore and disk
                provisioning type for individual disks of the replica VM.
    """

    vm_object: InventoryObjectModel
    resource_pool: InventoryObjectModel | Unset = UNSET
    folder: InventoryObjectModel | Unset = UNSET
    configuration_files_datastore_mapping: InventoryObjectModel | Unset = UNSET
    disk_files_mapping: list[VSphereReplicaJobDestinationFilesMappingModel] | Unset = (
        UNSET
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vm_object = self.vm_object.to_dict()

        resource_pool: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resource_pool, Unset):
            resource_pool = self.resource_pool.to_dict()

        folder: dict[str, Any] | Unset = UNSET
        if not isinstance(self.folder, Unset):
            folder = self.folder.to_dict()

        configuration_files_datastore_mapping: dict[str, Any] | Unset = UNSET
        if not isinstance(self.configuration_files_datastore_mapping, Unset):
            configuration_files_datastore_mapping = (
                self.configuration_files_datastore_mapping.to_dict()
            )

        disk_files_mapping: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.disk_files_mapping, Unset):
            disk_files_mapping = []
            for disk_files_mapping_item_data in self.disk_files_mapping:
                disk_files_mapping_item = disk_files_mapping_item_data.to_dict()
                disk_files_mapping.append(disk_files_mapping_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vmObject": vm_object,
            }
        )
        if resource_pool is not UNSET:
            field_dict["resourcePool"] = resource_pool
        if folder is not UNSET:
            field_dict["folder"] = folder
        if configuration_files_datastore_mapping is not UNSET:
            field_dict["configurationFilesDatastoreMapping"] = (
                configuration_files_datastore_mapping
            )
        if disk_files_mapping is not UNSET:
            field_dict["diskFilesMapping"] = disk_files_mapping

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inventory_object_model import InventoryObjectModel
        from ..models.v_sphere_replica_job_destination_files_mapping_model import (
            VSphereReplicaJobDestinationFilesMappingModel,
        )

        d = dict(src_dict)
        vm_object = InventoryObjectModel.from_dict(d.pop("vmObject"))

        _resource_pool = d.pop("resourcePool", UNSET)
        resource_pool: InventoryObjectModel | Unset
        if isinstance(_resource_pool, Unset):
            resource_pool = UNSET
        else:
            resource_pool = InventoryObjectModel.from_dict(_resource_pool)

        _folder = d.pop("folder", UNSET)
        folder: InventoryObjectModel | Unset
        if isinstance(_folder, Unset):
            folder = UNSET
        else:
            folder = InventoryObjectModel.from_dict(_folder)

        _configuration_files_datastore_mapping = d.pop(
            "configurationFilesDatastoreMapping", UNSET
        )
        configuration_files_datastore_mapping: InventoryObjectModel | Unset
        if isinstance(_configuration_files_datastore_mapping, Unset):
            configuration_files_datastore_mapping = UNSET
        else:
            configuration_files_datastore_mapping = InventoryObjectModel.from_dict(
                _configuration_files_datastore_mapping
            )

        _disk_files_mapping = d.pop("diskFilesMapping", UNSET)
        disk_files_mapping: (
            list[VSphereReplicaJobDestinationFilesMappingModel] | Unset
        ) = UNSET
        if _disk_files_mapping is not UNSET:
            disk_files_mapping = []
            for disk_files_mapping_item_data in _disk_files_mapping:
                disk_files_mapping_item = (
                    VSphereReplicaJobDestinationFilesMappingModel.from_dict(
                        disk_files_mapping_item_data
                    )
                )

                disk_files_mapping.append(disk_files_mapping_item)

        v_sphere_universal_cdp_destination_mapping_rule_model = cls(
            vm_object=vm_object,
            resource_pool=resource_pool,
            folder=folder,
            configuration_files_datastore_mapping=configuration_files_datastore_mapping,
            disk_files_mapping=disk_files_mapping,
        )

        v_sphere_universal_cdp_destination_mapping_rule_model.additional_properties = d
        return v_sphere_universal_cdp_destination_mapping_rule_model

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
