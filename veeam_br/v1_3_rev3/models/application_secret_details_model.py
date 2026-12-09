from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ApplicationSecretDetailsModel")


@_attrs_define
class ApplicationSecretDetailsModel:
    """Client secret details. The details do not contain the secret itself. The secret is returned only once, in the
    response of the [Set Application Secret](Applications#operation/SetApplicationSecret) request.

        Attributes:
            creation_time (datetime.datetime): Date and time when the secret was created.
            expiration_time (datetime.datetime): Date and time when the secret expires. After this time, the secret can no
                longer be used to authenticate.
    """

    creation_time: datetime.datetime
    expiration_time: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        creation_time = self.creation_time.isoformat()

        expiration_time = self.expiration_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "creationTime": creation_time,
                "expirationTime": expiration_time,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        creation_time = datetime.datetime.fromisoformat(d.pop("creationTime"))

        expiration_time = datetime.datetime.fromisoformat(d.pop("expirationTime"))

        application_secret_details_model = cls(
            creation_time=creation_time,
            expiration_time=expiration_time,
        )

        application_secret_details_model.additional_properties = d
        return application_secret_details_model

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
