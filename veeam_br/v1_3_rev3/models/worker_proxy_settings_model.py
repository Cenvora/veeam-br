from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.worker_proxy_network_settings_model import (
        WorkerProxyNetworkSettingsModel,
    )


T = TypeVar("T", bound="WorkerProxySettingsModel")


@_attrs_define
class WorkerProxySettingsModel:
    """Platform worker settings.

    Attributes:
        name (str): Worker name. The name can be up to 40 characters long and can contain only Latin letters, digits and
            hyphens (-).
        cluster_id (str): ID of the cluster whose machines the worker will back up. To get the ID, run the [Get All
            Servers](Inventory-Browser#operation/GetAllInventoryHosts) request and use the `objectId` of the Red Hat
            OpenStack or Virtuozzo server.
        network_settings (WorkerProxyNetworkSettingsModel): Worker network settings.
        region_id (str | Unset): ID of the region where the worker is deployed. To get the ID, run the [Get Inventory
            Objects](Inventory-Browser#operation/GetInventoryObjects) request and use the `objectId` value of the `Region`
            object.
        project_id (str | Unset): ID of the OpenStack project where the worker is deployed. To get the ID, run the [Get
            Inventory Objects](Inventory-Browser#operation/GetInventoryObjects) request and use the `objectId` value of the
            `Project` object.
        storage_container_id (str | Unset): ID of the storage container where the worker VM disks are stored. To get the
            ID, run the [Get Inventory Objects](Inventory-Browser#operation/GetInventoryObjects) request and use the
            `objectId` value of the `StorageContainer` object.
        max_concurrent_tasks (int | Unset): Maximum number of backup and restore operations the worker can handle in
            parallel. Default: 4.
        cpu_count (int | Unset): Number of vCPUs allocated to the worker VM. Default: 6.
        memory_gb (int | Unset): Amount of memory allocated to the worker VM, in gigabytes. Default: 6.
        affinity_settings (Any | Unset): Worker affinity settings. Specify either `availabilityZone` or `hostId`. To use
            no affinity, omit the `affinitySettings` property.
    """

    name: str
    cluster_id: str
    network_settings: WorkerProxyNetworkSettingsModel
    region_id: str | Unset = UNSET
    project_id: str | Unset = UNSET
    storage_container_id: str | Unset = UNSET
    max_concurrent_tasks: int | Unset = 4
    cpu_count: int | Unset = 6
    memory_gb: int | Unset = 6
    affinity_settings: Any | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        cluster_id = self.cluster_id

        network_settings = self.network_settings.to_dict()

        region_id = self.region_id

        project_id = self.project_id

        storage_container_id = self.storage_container_id

        max_concurrent_tasks = self.max_concurrent_tasks

        cpu_count = self.cpu_count

        memory_gb = self.memory_gb

        affinity_settings: Any | Unset
        if isinstance(self.affinity_settings, Unset):
            affinity_settings = UNSET
        else:
            affinity_settings = self.affinity_settings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "clusterId": cluster_id,
                "networkSettings": network_settings,
            }
        )
        if region_id is not UNSET:
            field_dict["regionId"] = region_id
        if project_id is not UNSET:
            field_dict["projectId"] = project_id
        if storage_container_id is not UNSET:
            field_dict["storageContainerId"] = storage_container_id
        if max_concurrent_tasks is not UNSET:
            field_dict["maxConcurrentTasks"] = max_concurrent_tasks
        if cpu_count is not UNSET:
            field_dict["cpuCount"] = cpu_count
        if memory_gb is not UNSET:
            field_dict["memoryGb"] = memory_gb
        if affinity_settings is not UNSET:
            field_dict["affinitySettings"] = affinity_settings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.worker_proxy_network_settings_model import (
            WorkerProxyNetworkSettingsModel,
        )

        d = dict(src_dict)
        name = d.pop("name")

        cluster_id = d.pop("clusterId")

        network_settings = WorkerProxyNetworkSettingsModel.from_dict(
            d.pop("networkSettings")
        )

        region_id = d.pop("regionId", UNSET)

        project_id = d.pop("projectId", UNSET)

        storage_container_id = d.pop("storageContainerId", UNSET)

        max_concurrent_tasks = d.pop("maxConcurrentTasks", UNSET)

        cpu_count = d.pop("cpuCount", UNSET)

        memory_gb = d.pop("memoryGb", UNSET)

        def _parse_affinity_settings(data: object) -> Any | Unset:
            if isinstance(data, Unset):
                return data
            return cast(Any | Unset, data)

        affinity_settings = _parse_affinity_settings(d.pop("affinitySettings", UNSET))

        worker_proxy_settings_model = cls(
            name=name,
            cluster_id=cluster_id,
            network_settings=network_settings,
            region_id=region_id,
            project_id=project_id,
            storage_container_id=storage_container_id,
            max_concurrent_tasks=max_concurrent_tasks,
            cpu_count=cpu_count,
            memory_gb=memory_gb,
            affinity_settings=affinity_settings,
        )

        worker_proxy_settings_model.additional_properties = d
        return worker_proxy_settings_model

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
