from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_disk_info_process_state import EDiskInfoProcessState
from ..models.e_disk_info_type import EDiskInfoType
from ..models.e_platform_type import EPlatformType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_restore_point_disk_storage_container_model import (
        ObjectRestorePointDiskStorageContainerModel,
    )


T = TypeVar("T", bound="RedHatOpenStackObjectRestorePointDiskModel")


@_attrs_define
class RedHatOpenStackObjectRestorePointDiskModel:
    """Red Hat OpenStack disk. The `storageContainer` property is absent if Veeam Backup & Replication cannot get the
    volume type of the disk.

        Attributes:
            platform (EPlatformType): Platform type.<p>`Test` is the platform of SureBackup content scan job
                (`SureBackupContentScan`) — backup verification and content scanning with antivirus software or YARA rules.</p>
            uid (str): Disk ID.
            type_ (EDiskInfoType): Disk type.
            name (str): Disk name.
            state (EDiskInfoProcessState): Process state of the disk.
            capacity (int | Unset): Disk capacity.
            storage_container (ObjectRestorePointDiskStorageContainerModel | Unset): Storage container of the disk in the
                source VM. For Red Hat OpenStack and Virtuozzo, it is the Cinder volume type of the disk.
    """

    platform: EPlatformType
    uid: str
    type_: EDiskInfoType
    name: str
    state: EDiskInfoProcessState
    capacity: int | Unset = UNSET
    storage_container: ObjectRestorePointDiskStorageContainerModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform = self.platform.value

        uid = self.uid

        type_ = self.type_.value

        name = self.name

        state = self.state.value

        capacity = self.capacity

        storage_container: dict[str, Any] | Unset = UNSET
        if not isinstance(self.storage_container, Unset):
            storage_container = self.storage_container.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform": platform,
                "uid": uid,
                "type": type_,
                "name": name,
                "state": state,
            }
        )
        if capacity is not UNSET:
            field_dict["capacity"] = capacity
        if storage_container is not UNSET:
            field_dict["storageContainer"] = storage_container

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.object_restore_point_disk_storage_container_model import (
            ObjectRestorePointDiskStorageContainerModel,
        )

        d = dict(src_dict)
        platform = EPlatformType(d.pop("platform"))

        uid = d.pop("uid")

        type_ = EDiskInfoType(d.pop("type"))

        name = d.pop("name")

        state = EDiskInfoProcessState(d.pop("state"))

        capacity = d.pop("capacity", UNSET)

        _storage_container = d.pop("storageContainer", UNSET)
        storage_container: ObjectRestorePointDiskStorageContainerModel | Unset
        if isinstance(_storage_container, Unset):
            storage_container = UNSET
        else:
            storage_container = ObjectRestorePointDiskStorageContainerModel.from_dict(
                _storage_container
            )

        red_hat_open_stack_object_restore_point_disk_model = cls(
            platform=platform,
            uid=uid,
            type_=type_,
            name=name,
            state=state,
            capacity=capacity,
            storage_container=storage_container,
        )

        red_hat_open_stack_object_restore_point_disk_model.additional_properties = d
        return red_hat_open_stack_object_restore_point_disk_model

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
