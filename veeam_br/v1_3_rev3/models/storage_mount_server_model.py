from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_storage_mount_server_type import EStorageMountServerType

T = TypeVar("T", bound="StorageMountServerModel")


@_attrs_define
class StorageMountServerModel:
    """Mount server used by a role of the storage host.

    Attributes:
        type_ (EStorageMountServerType): Type of the mount server used to back up from storage snapshots.
        id (UUID): ID of the managed server that acts as the mount server. To get the ID, run the [Get All
            Servers](Managed-Servers#operation/GetAllManagedServers) request.
    """

    type_: EStorageMountServerType
    id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        id = str(self.id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = EStorageMountServerType(d.pop("type"))

        id = UUID(d.pop("id"))

        storage_mount_server_model = cls(
            type_=type_,
            id=id,
        )

        storage_mount_server_model.additional_properties = d
        return storage_mount_server_model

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
