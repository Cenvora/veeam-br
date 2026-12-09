from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.e_credentials_type import ECredentialsType
from ..models.e_kube_virt_credentials_type_name import EKubeVirtCredentialsTypeName
from ..types import UNSET, Unset

T = TypeVar("T", bound="KubeVirtCredentialsModel")


@_attrs_define
class KubeVirtCredentialsModel:
    """KubeVirt credentials.

    Attributes:
        id (UUID): ID of the credentials record.
        username (str): User name.
        description (str): Description of the credentials record.
        type_ (ECredentialsType): Credentials type.
        creation_time (datetime.datetime): Date and time when the credentials were created.
        type_name (EKubeVirtCredentialsTypeName): Credentials type reported by the KubeVirt platform service plug-in.
        platform_id (UUID): ID of the platform service that owns the credentials type.
        unique_id (str | Unset): Unique ID that identifies the credentials record.
        is_default_appliance (bool | Unset): If `true`, the credentials record is a preset record of a default
            appliance, such as a helper appliance or a provider-side or tenant-side network extension appliance.
        password (str | Unset): Token of the credentials record. Write-only: it is accepted in requests and omitted from
            responses. If omitted or empty on update, the stored token is kept.
    """

    id: UUID
    username: str
    description: str
    type_: ECredentialsType
    creation_time: datetime.datetime
    type_name: EKubeVirtCredentialsTypeName
    platform_id: UUID
    unique_id: str | Unset = UNSET
    is_default_appliance: bool | Unset = UNSET
    password: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        username = self.username

        description = self.description

        type_ = self.type_.value

        creation_time = self.creation_time.isoformat()

        type_name = self.type_name.value

        platform_id = str(self.platform_id)

        unique_id = self.unique_id

        is_default_appliance = self.is_default_appliance

        password = self.password

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "username": username,
                "description": description,
                "type": type_,
                "creationTime": creation_time,
                "typeName": type_name,
                "platformId": platform_id,
            }
        )
        if unique_id is not UNSET:
            field_dict["uniqueId"] = unique_id
        if is_default_appliance is not UNSET:
            field_dict["isDefaultAppliance"] = is_default_appliance
        if password is not UNSET:
            field_dict["password"] = password

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        username = d.pop("username")

        description = d.pop("description")

        type_ = ECredentialsType(d.pop("type"))

        creation_time = isoparse(d.pop("creationTime"))

        type_name = EKubeVirtCredentialsTypeName(d.pop("typeName"))

        platform_id = UUID(d.pop("platformId"))

        unique_id = d.pop("uniqueId", UNSET)

        is_default_appliance = d.pop("isDefaultAppliance", UNSET)

        password = d.pop("password", UNSET)

        kube_virt_credentials_model = cls(
            id=id,
            username=username,
            description=description,
            type_=type_,
            creation_time=creation_time,
            type_name=type_name,
            platform_id=platform_id,
            unique_id=unique_id,
            is_default_appliance=is_default_appliance,
            password=password,
        )

        kube_virt_credentials_model.additional_properties = d
        return kube_virt_credentials_model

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
