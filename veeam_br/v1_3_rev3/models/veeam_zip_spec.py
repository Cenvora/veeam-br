from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_compression_level import ECompressionLevel
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backup_storage_settings_encryption_model import (
        BackupStorageSettingsEncryptionModel,
    )
    from ..models.inventory_object_model import InventoryObjectModel
    from ..models.veeam_zip_auto_delete_model import VeeamZipAutoDeleteModel
    from ..models.veeam_zip_destination_model import VeeamZipDestinationModel


T = TypeVar("T", bound="VeeamZipSpec")


@_attrs_define
class VeeamZipSpec:
    """Settings for VeeamZIP of one or more VMs. All VMs must belong to the same platform, which you specify in the
    `platform` property of each item of the `vms` array. VeeamZIP supports the `VSphere`, `HyperV` and `CloudDirector`
    platforms.

        Attributes:
            vms (list[InventoryObjectModel]): VMs to back up in a single VeeamZIP run. All VMs must belong to the same
                platform. Backing up multiple VMs to an object storage repository is not supported.
            destination (VeeamZipDestinationModel | Unset): Destination that stores the resulting VeeamZIP file.
            compression_level (ECompressionLevel | Unset): Compression level.
            encryption (BackupStorageSettingsEncryptionModel | Unset): Encryption of backup files.
            disable_guest_quiescence (bool | Unset): If `true`, Veeam Backup & Replication creates a crash-consistent
                VeeamZIP backup without quiescing the VM guest OS.
            auto_delete (VeeamZipAutoDeleteModel | Unset): Auto-deletion (retention) settings for a VeeamZIP backup.
    """

    vms: list[InventoryObjectModel]
    destination: VeeamZipDestinationModel | Unset = UNSET
    compression_level: ECompressionLevel | Unset = UNSET
    encryption: BackupStorageSettingsEncryptionModel | Unset = UNSET
    disable_guest_quiescence: bool | Unset = UNSET
    auto_delete: VeeamZipAutoDeleteModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vms = []
        for vms_item_data in self.vms:
            vms_item = vms_item_data.to_dict()
            vms.append(vms_item)

        destination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.destination, Unset):
            destination = self.destination.to_dict()

        compression_level: str | Unset = UNSET
        if not isinstance(self.compression_level, Unset):
            compression_level = self.compression_level.value

        encryption: dict[str, Any] | Unset = UNSET
        if not isinstance(self.encryption, Unset):
            encryption = self.encryption.to_dict()

        disable_guest_quiescence = self.disable_guest_quiescence

        auto_delete: dict[str, Any] | Unset = UNSET
        if not isinstance(self.auto_delete, Unset):
            auto_delete = self.auto_delete.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vms": vms,
            }
        )
        if destination is not UNSET:
            field_dict["destination"] = destination
        if compression_level is not UNSET:
            field_dict["compressionLevel"] = compression_level
        if encryption is not UNSET:
            field_dict["encryption"] = encryption
        if disable_guest_quiescence is not UNSET:
            field_dict["disableGuestQuiescence"] = disable_guest_quiescence
        if auto_delete is not UNSET:
            field_dict["autoDelete"] = auto_delete

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.backup_storage_settings_encryption_model import (
            BackupStorageSettingsEncryptionModel,
        )
        from ..models.inventory_object_model import InventoryObjectModel
        from ..models.veeam_zip_auto_delete_model import VeeamZipAutoDeleteModel
        from ..models.veeam_zip_destination_model import VeeamZipDestinationModel

        d = dict(src_dict)
        vms = []
        _vms = d.pop("vms")
        for vms_item_data in _vms:
            vms_item = InventoryObjectModel.from_dict(vms_item_data)

            vms.append(vms_item)

        _destination = d.pop("destination", UNSET)
        destination: VeeamZipDestinationModel | Unset
        if isinstance(_destination, Unset):
            destination = UNSET
        else:
            destination = VeeamZipDestinationModel.from_dict(_destination)

        _compression_level = d.pop("compressionLevel", UNSET)
        compression_level: ECompressionLevel | Unset
        if isinstance(_compression_level, Unset):
            compression_level = UNSET
        else:
            compression_level = ECompressionLevel(_compression_level)

        _encryption = d.pop("encryption", UNSET)
        encryption: BackupStorageSettingsEncryptionModel | Unset
        if isinstance(_encryption, Unset):
            encryption = UNSET
        else:
            encryption = BackupStorageSettingsEncryptionModel.from_dict(_encryption)

        disable_guest_quiescence = d.pop("disableGuestQuiescence", UNSET)

        _auto_delete = d.pop("autoDelete", UNSET)
        auto_delete: VeeamZipAutoDeleteModel | Unset
        if isinstance(_auto_delete, Unset):
            auto_delete = UNSET
        else:
            auto_delete = VeeamZipAutoDeleteModel.from_dict(_auto_delete)

        veeam_zip_spec = cls(
            vms=vms,
            destination=destination,
            compression_level=compression_level,
            encryption=encryption,
            disable_guest_quiescence=disable_guest_quiescence,
            auto_delete=auto_delete,
        )

        veeam_zip_spec.additional_properties = d
        return veeam_zip_spec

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
