from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_cloud_credentials_type import ECloudCredentialsType
from ..types import UNSET, Unset

T = TypeVar("T", bound="OciCloudCredentialsSpec")


@_attrs_define
class OciCloudCredentialsSpec:
    """Settings for an Oracle Cloud Infrastructure account whose credentials a registration session has validated.

    Attributes:
        type_ (ECloudCredentialsType): Cloud credentials type.
        connection_name (str): Name under which the account will be shown in Veeam Backup & Replication.
        registration_token (UUID): Registration token. The token is the `resourceId` of the `OciAccountRegistration`
            session that the [Validate Oracle Cloud Infrastructure Account
            Credentials](Credentials#operation/RegisterOciAccount) request started, once the session has finished
            successfully. The token is valid for 30 minutes by default and can be used once. It becomes the ID of the
            account.
        description (str | Unset): Description of the cloud credentials record.
        unique_id (UUID | Unset): Unique ID that identifies the cloud credentials record.
    """

    type_: ECloudCredentialsType
    connection_name: str
    registration_token: UUID
    description: str | Unset = UNSET
    unique_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        connection_name = self.connection_name

        registration_token = str(self.registration_token)

        description = self.description

        unique_id: str | Unset = UNSET
        if not isinstance(self.unique_id, Unset):
            unique_id = str(self.unique_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "connectionName": connection_name,
                "registrationToken": registration_token,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if unique_id is not UNSET:
            field_dict["uniqueId"] = unique_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = ECloudCredentialsType(d.pop("type"))

        connection_name = d.pop("connectionName")

        registration_token = UUID(d.pop("registrationToken"))

        description = d.pop("description", UNSET)

        _unique_id = d.pop("uniqueId", UNSET)
        unique_id: UUID | Unset
        if isinstance(_unique_id, Unset):
            unique_id = UNSET
        else:
            unique_id = UUID(_unique_id)

        oci_cloud_credentials_spec = cls(
            type_=type_,
            connection_name=connection_name,
            registration_token=registration_token,
            description=description,
            unique_id=unique_id,
        )

        oci_cloud_credentials_spec.additional_properties = d
        return oci_cloud_credentials_spec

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
