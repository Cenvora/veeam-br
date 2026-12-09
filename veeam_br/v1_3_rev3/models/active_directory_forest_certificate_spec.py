from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ActiveDirectoryForestCertificateSpec")


@_attrs_define
class ActiveDirectoryForestCertificateSpec:
    """Settings for getting the TLS certificate of a domain controller.

    Attributes:
        server_name (str): Full DNS name of any domain controller in the forest.
        credentials_id (UUID): ID of a standard credentials record used to connect to the domain controller. To get the
            ID, run the [Get All Credentials](Credentials#operation/GetAllCreds) request.
    """

    server_name: str
    credentials_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        server_name = self.server_name

        credentials_id = str(self.credentials_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "serverName": server_name,
                "credentialsId": credentials_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        server_name = d.pop("serverName")

        credentials_id = UUID(d.pop("credentialsId"))

        active_directory_forest_certificate_spec = cls(
            server_name=server_name,
            credentials_id=credentials_id,
        )

        active_directory_forest_certificate_spec.additional_properties = d
        return active_directory_forest_certificate_spec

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
