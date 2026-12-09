from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ApplicationBackupRepositoryModel")


@_attrs_define
class ApplicationBackupRepositoryModel:
    """Application backup repository.

    Attributes:
        id (UUID): ID of the application backup repository.
        name (str): Name of the application backup repository.
        host_id (UUID): ID of the Linux server that hosts the application backup repository. To get details of the
            server, run the [Get Server](Managed-Servers#operation/GetManagedServer) request.
        description (str | Unset): Description of the application backup repository.
    """

    id: UUID
    name: str
    host_id: UUID
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        host_id = str(self.host_id)

        description = self.description

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "hostId": host_id,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        host_id = UUID(d.pop("hostId"))

        description = d.pop("description", UNSET)

        application_backup_repository_model = cls(
            id=id,
            name=name,
            host_id=host_id,
            description=description,
        )

        application_backup_repository_model.additional_properties = d
        return application_backup_repository_model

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
