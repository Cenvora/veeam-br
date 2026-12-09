from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_application_backup_policy_object_type import (
    EApplicationBackupPolicyObjectType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ApplicationBackupPolicyObjectModel")


@_attrs_define
class ApplicationBackupPolicyObjectModel:
    """Inventory object of an application backup policy: an object of the backup scope, or an object that has its own
    credentials or processing options. In requests, Veeam Backup & Replication identifies the object by `id` and ignores
    `type`. The response always contains `type`.

        Attributes:
            id (UUID): ID of the inventory object: the protection group ID for a protection group, the plug-in ID for a
                computer, the plug-in cluster ID for a cluster, or the discovered plug-in entity ID for systems, Oracle homes,
                instances and databases.
            name (str | Unset): Name of the object. Veeam Backup & Replication ignores this value in requests and identifies
                the object by ID.
            type_ (EApplicationBackupPolicyObjectType | Unset): Type of an object in the scope of an application backup
                policy.

                | Enum Value | Description |
                |---|---|
                | ProtectionGroup | Protection group. |
                | Cluster | Cluster. |
                | SapSystem | SAP system. |
                | SapDatabase | SAP database. |
                | OracleHome | Oracle home. Applies to Oracle RMAN sources and SAP on Oracle sources. |
                | OracleDatabase | Oracle database. |
                | SqlInstance | Microsoft SQL Server instance. |
                | SqlDatabase | Microsoft SQL Server database. |
                | ComputerWindows | Managed plug-in server that runs Microsoft Windows. |
                | ComputerLinux | Managed plug-in server that runs Linux. |
            parent_container_id (UUID | Unset): ID of the protection group through which the object is included. An object
                can belong to several protection groups, so you must specify this ID for objects in `databases.includes`. For
                protection groups, the property is omitted. To get the ID, run the [Get Protection
                Groups](Agents#operation/GetAllProtectionGroups) request.
    """

    id: UUID
    name: str | Unset = UNSET
    type_: EApplicationBackupPolicyObjectType | Unset = UNSET
    parent_container_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        parent_container_id: str | Unset = UNSET
        if not isinstance(self.parent_container_id, Unset):
            parent_container_id = str(self.parent_container_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if type_ is not UNSET:
            field_dict["type"] = type_
        if parent_container_id is not UNSET:
            field_dict["parentContainerId"] = parent_container_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: EApplicationBackupPolicyObjectType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = EApplicationBackupPolicyObjectType(_type_)

        _parent_container_id = d.pop("parentContainerId", UNSET)
        parent_container_id: UUID | Unset
        if isinstance(_parent_container_id, Unset):
            parent_container_id = UNSET
        else:
            parent_container_id = UUID(_parent_container_id)

        application_backup_policy_object_model = cls(
            id=id,
            name=name,
            type_=type_,
            parent_container_id=parent_container_id,
        )

        application_backup_policy_object_model.additional_properties = d
        return application_backup_policy_object_model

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
