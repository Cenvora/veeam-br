from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_platform_plugin_vm_restore_type import EPlatformPluginVMRestoreType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.red_hat_open_stack_disk_restore_spec import (
        RedHatOpenStackDiskRestoreSpec,
    )
    from ..models.red_hat_open_stack_object_model import RedHatOpenStackObjectModel
    from ..models.red_hat_open_stack_restore_target_network_spec import (
        RedHatOpenStackRestoreTargetNetworkSpec,
    )


T = TypeVar("T", bound="EntireRedHatOpenStackVMCustomizedRestoreSpec")


@_attrs_define
class EntireRedHatOpenStackVMCustomizedRestoreSpec:
    """Restore to a new location or with different settings. To get the target server, run the [Get All Servers](Inventory-
    Browser#operation/GetAllInventoryHosts) request. To get the restore targets, run the [Get Inventory
    Objects](Inventory-Browser#operation/GetInventoryObjects) request for the target server, and pass the returned Red
    Hat OpenStack objects as they are. The availability zone and the `Network`, `SecurityGroup`, `Flavor` and
    `StorageContainer` objects must belong to the target region.

    - `targetServer` must be an object of the `OpenStack` type.
    - `project` must be an object of the `Project` type.
    - `region` must be an object of the `Region` type.
    - `availabilityZone` must be an object of the `AvailabilityZone` type. If not specified, the availability zone is
    selected by the OpenStack scheduler.
    - `flavor` must be an object of the `Flavor` type. Required if the restore point is not a Red Hat OpenStack backup.
    If not specified, Veeam Backup & Replication uses the flavor recorded in the backup.

        Attributes:
            restore_point_id (UUID): ID of the restore point. To get the ID, run the [Get All Restore Points](Restore-
                Points#operation/GetAllObjectRestorePoints) request.
            type_ (EPlatformPluginVMRestoreType): Target platform plug-in and restore mode.

                | Enum Value | Description |
                |---|---|
                | RedHatOpenStackOriginalLocation | Veeam Backup & Replication restores the entire VM to its original location
                on a Red Hat OpenStack server with initial VM settings. |
                | RedHatOpenStackCustomized | Veeam Backup & Replication restores the entire VM to a new location or to the
                original location on a Red Hat OpenStack server with new settings. |
                | VirtuozzoOriginalLocation | Veeam Backup & Replication restores the entire VM to its original location on a
                Virtuozzo server with initial VM settings. |
                | VirtuozzoCustomized | Veeam Backup & Replication restores the entire VM to a new location or to the original
                location on a Virtuozzo server with new settings. |
            target_server (RedHatOpenStackObjectModel): Red Hat OpenStack object.
            project (RedHatOpenStackObjectModel): Red Hat OpenStack object.
            region (RedHatOpenStackObjectModel): Red Hat OpenStack object.
            disk_settings (list[RedHatOpenStackDiskRestoreSpec]): Array of target storage container settings, one item for
                each disk of the VM. The array must contain settings for every disk of the restore point. Each disk can be
                specified only once.
            power_up (bool | Unset): If `true`, Veeam Backup & Replication powers on the restored VM after the restore
                operation completes. Default: False.
            reason (str | Unset): Reason for restoring the VM.
            vm_name (str | Unset): Name of the restored VM. If you do not specify the name, Veeam Backup & Replication uses
                the original VM name.
            network (RedHatOpenStackRestoreTargetNetworkSpec | Unset): Network to which the restored VM will be connected.
                To get information about available target networks and security groups, run the [Get Inventory
                Objects](Inventory-Browser#operation/GetInventoryObjects) request and use the `Network` and `SecurityGroup`
                objects of the target region.
            availability_zone (RedHatOpenStackObjectModel | Unset): Red Hat OpenStack object.
            flavor (RedHatOpenStackObjectModel | Unset): Red Hat OpenStack object.
    """

    restore_point_id: UUID
    type_: EPlatformPluginVMRestoreType
    target_server: RedHatOpenStackObjectModel
    project: RedHatOpenStackObjectModel
    region: RedHatOpenStackObjectModel
    disk_settings: list[RedHatOpenStackDiskRestoreSpec]
    power_up: bool | Unset = False
    reason: str | Unset = UNSET
    vm_name: str | Unset = UNSET
    network: RedHatOpenStackRestoreTargetNetworkSpec | Unset = UNSET
    availability_zone: RedHatOpenStackObjectModel | Unset = UNSET
    flavor: RedHatOpenStackObjectModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        restore_point_id = str(self.restore_point_id)

        type_ = self.type_.value

        target_server = self.target_server.to_dict()

        project = self.project.to_dict()

        region = self.region.to_dict()

        disk_settings = []
        for disk_settings_item_data in self.disk_settings:
            disk_settings_item = disk_settings_item_data.to_dict()
            disk_settings.append(disk_settings_item)

        power_up = self.power_up

        reason = self.reason

        vm_name = self.vm_name

        network: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.to_dict()

        availability_zone: dict[str, Any] | Unset = UNSET
        if not isinstance(self.availability_zone, Unset):
            availability_zone = self.availability_zone.to_dict()

        flavor: dict[str, Any] | Unset = UNSET
        if not isinstance(self.flavor, Unset):
            flavor = self.flavor.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "restorePointId": restore_point_id,
                "type": type_,
                "targetServer": target_server,
                "project": project,
                "region": region,
                "diskSettings": disk_settings,
            }
        )
        if power_up is not UNSET:
            field_dict["powerUp"] = power_up
        if reason is not UNSET:
            field_dict["reason"] = reason
        if vm_name is not UNSET:
            field_dict["vmName"] = vm_name
        if network is not UNSET:
            field_dict["network"] = network
        if availability_zone is not UNSET:
            field_dict["availabilityZone"] = availability_zone
        if flavor is not UNSET:
            field_dict["flavor"] = flavor

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.red_hat_open_stack_disk_restore_spec import (
            RedHatOpenStackDiskRestoreSpec,
        )
        from ..models.red_hat_open_stack_object_model import RedHatOpenStackObjectModel
        from ..models.red_hat_open_stack_restore_target_network_spec import (
            RedHatOpenStackRestoreTargetNetworkSpec,
        )

        d = dict(src_dict)
        restore_point_id = UUID(d.pop("restorePointId"))

        type_ = EPlatformPluginVMRestoreType(d.pop("type"))

        target_server = RedHatOpenStackObjectModel.from_dict(d.pop("targetServer"))

        project = RedHatOpenStackObjectModel.from_dict(d.pop("project"))

        region = RedHatOpenStackObjectModel.from_dict(d.pop("region"))

        disk_settings = []
        _disk_settings = d.pop("diskSettings")
        for disk_settings_item_data in _disk_settings:
            disk_settings_item = RedHatOpenStackDiskRestoreSpec.from_dict(
                disk_settings_item_data
            )

            disk_settings.append(disk_settings_item)

        power_up = d.pop("powerUp", UNSET)

        reason = d.pop("reason", UNSET)

        vm_name = d.pop("vmName", UNSET)

        _network = d.pop("network", UNSET)
        network: RedHatOpenStackRestoreTargetNetworkSpec | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = RedHatOpenStackRestoreTargetNetworkSpec.from_dict(_network)

        _availability_zone = d.pop("availabilityZone", UNSET)
        availability_zone: RedHatOpenStackObjectModel | Unset
        if isinstance(_availability_zone, Unset):
            availability_zone = UNSET
        else:
            availability_zone = RedHatOpenStackObjectModel.from_dict(_availability_zone)

        _flavor = d.pop("flavor", UNSET)
        flavor: RedHatOpenStackObjectModel | Unset
        if isinstance(_flavor, Unset):
            flavor = UNSET
        else:
            flavor = RedHatOpenStackObjectModel.from_dict(_flavor)

        entire_red_hat_open_stack_vm_customized_restore_spec = cls(
            restore_point_id=restore_point_id,
            type_=type_,
            target_server=target_server,
            project=project,
            region=region,
            disk_settings=disk_settings,
            power_up=power_up,
            reason=reason,
            vm_name=vm_name,
            network=network,
            availability_zone=availability_zone,
            flavor=flavor,
        )

        entire_red_hat_open_stack_vm_customized_restore_spec.additional_properties = d
        return entire_red_hat_open_stack_vm_customized_restore_spec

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
