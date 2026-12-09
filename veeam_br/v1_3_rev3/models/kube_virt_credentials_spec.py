from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_credentials_type import ECredentialsType
from ..models.e_kube_virt_credentials_type_name import EKubeVirtCredentialsTypeName
from ..types import UNSET, Unset

T = TypeVar("T", bound="KubeVirtCredentialsSpec")


@_attrs_define
class KubeVirtCredentialsSpec:
    """Credential settings for KubeVirt.

    Attributes:
        username (str): User name.
        type_ (ECredentialsType): Credentials type.
        password (str): Token issued by the KubeVirt platform service.
        type_name (EKubeVirtCredentialsTypeName): Credentials type reported by the KubeVirt platform service plug-in.
        platform_id (UUID): ID of the platform service that owns the credentials type. The only supported value is
            `3b4a0124-3fc3-4557-a577-b795be2b2f2e`.
        description (str | Unset): Description of the credentials record.
        unique_id (str | Unset): Unique ID that identifies the credentials record.
    """

    username: str
    type_: ECredentialsType
    password: str
    type_name: EKubeVirtCredentialsTypeName
    platform_id: UUID
    description: str | Unset = UNSET
    unique_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        username = self.username

        type_ = self.type_.value

        password = self.password

        type_name = self.type_name.value

        platform_id = str(self.platform_id)

        description = self.description

        unique_id = self.unique_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "username": username,
                "type": type_,
                "password": password,
                "typeName": type_name,
                "platformId": platform_id,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if unique_id is not UNSET:
            field_dict["uniqueId"] = unique_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        username = d.pop("username")

        type_ = ECredentialsType(d.pop("type"))

        password = d.pop("password")

        type_name = EKubeVirtCredentialsTypeName(d.pop("typeName"))

        platform_id = UUID(d.pop("platformId"))

        description = d.pop("description", UNSET)

        unique_id = d.pop("uniqueId", UNSET)

        kube_virt_credentials_spec = cls(
            username=username,
            type_=type_,
            password=password,
            type_name=type_name,
            platform_id=platform_id,
            description=description,
            unique_id=unique_id,
        )

        kube_virt_credentials_spec.additional_properties = d
        return kube_virt_credentials_spec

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
