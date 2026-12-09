from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.virtuozzo_object_model import VirtuozzoObjectModel


T = TypeVar("T", bound="VirtuozzoDiskRestoreSpec")


@_attrs_define
class VirtuozzoDiskRestoreSpec:
    """Target storage container settings for a single VM disk. `storageContainer` must be an object of the
    `StorageContainer` type (Cinder volume type).

        Attributes:
            disk_uid (str): Disk UID in the restore point. To get the UID, run the [Get Restore Point Disks](Restore-
                Points#operation/GetObjectRestorePointDisksWithFiltering) request.
            storage_container (VirtuozzoObjectModel): Virtuozzo object.
    """

    disk_uid: str
    storage_container: VirtuozzoObjectModel
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        disk_uid = self.disk_uid

        storage_container = self.storage_container.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "diskUid": disk_uid,
                "storageContainer": storage_container,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.virtuozzo_object_model import VirtuozzoObjectModel

        d = dict(src_dict)
        disk_uid = d.pop("diskUid")

        storage_container = VirtuozzoObjectModel.from_dict(d.pop("storageContainer"))

        virtuozzo_disk_restore_spec = cls(
            disk_uid=disk_uid,
            storage_container=storage_container,
        )

        virtuozzo_disk_restore_spec.additional_properties = d
        return virtuozzo_disk_restore_spec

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
