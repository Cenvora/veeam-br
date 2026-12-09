from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_storage_volume_filter_entry_type import EStorageVolumeFilterEntryType
from ..types import UNSET, Unset

T = TypeVar("T", bound="StorageVolumeFilterEntry")


@_attrs_define
class StorageVolumeFilterEntry:
    """Entry of the volume include or exclude list of a storage host. For a `Volume` entry, specify `internalId` and, on
    hosts with multiple storage systems, `storageInternalId`. For a `Wildcard` entry, specify the pattern in `name`; use
    the asterisk (*) character to substitute one or more characters.

        Attributes:
            type_ (EStorageVolumeFilterEntryType): Type of the volume filter entry. A `Volume` entry references a discovered
                infrastructure volume by the `internalId` and `storageInternalId` properties. A `Wildcard` entry matches volumes
                by the `name` pattern, for example, `prod-*`.
            name (str): For a `Volume` entry, the volume name on the storage system. For a `Wildcard` entry, the pattern. To
                substitute one or more characters, use the asterisk (*) character at the beginning, at the end or both.
            internal_id (str | Unset): Internal ID of the volume on the storage system. Required if `type` is `Volume`. For
                the `Wildcard` type, Veeam Backup & Replication ignores this value. To get the ID, run the [Get Infrastructure
                Volumes by Connection Settings](Storage-Hosts#operation/GetInfrastructureVolumesByConnection) request.
            storage_internal_id (str | Unset): Internal ID of the storage system that contains the volume. Specify it for
                `Volume` entries on hosts with multiple storage systems. For the `Wildcard` type, Veeam Backup & Replication
                ignores this value. To get the ID, run the [Get Infrastructure Volumes by Connection Settings](Storage-
                Hosts#operation/GetInfrastructureVolumesByConnection) request.
    """

    type_: EStorageVolumeFilterEntryType
    name: str
    internal_id: str | Unset = UNSET
    storage_internal_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        name = self.name

        internal_id = self.internal_id

        storage_internal_id = self.storage_internal_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "name": name,
            }
        )
        if internal_id is not UNSET:
            field_dict["internalId"] = internal_id
        if storage_internal_id is not UNSET:
            field_dict["storageInternalId"] = storage_internal_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = EStorageVolumeFilterEntryType(d.pop("type"))

        name = d.pop("name")

        internal_id = d.pop("internalId", UNSET)

        storage_internal_id = d.pop("storageInternalId", UNSET)

        storage_volume_filter_entry = cls(
            type_=type_,
            name=name,
            internal_id=internal_id,
            storage_internal_id=storage_internal_id,
        )

        storage_volume_filter_entry.additional_properties = d
        return storage_volume_filter_entry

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
