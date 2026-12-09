from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TokenModel")


@_attrs_define
class TokenModel:
    """Authentication details.

    Attributes:
        access_token (str): String that represents authorization issued to the client. It must be specified in all
            requests. An access token can be used multiple times, but its lifetime is 15 minutes.
        token_type (str): Type of the access token.
        expires_in (int): Lifetime of the access token in seconds.
        issued (datetime.datetime): Date and time when the access token is issued.
        expires (datetime.datetime): Date and time when the access token expires.
        refresh_token (str | Unset): String that is used to obtain a new access token if the current access token
            expires or becomes lost. A refresh token can be used only once, and its default lifetime is 24 hours. The
            refresh token is not issued for the `client_credentials` grant type.
    """

    access_token: str
    token_type: str
    expires_in: int
    issued: datetime.datetime
    expires: datetime.datetime
    refresh_token: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        access_token = self.access_token

        token_type = self.token_type

        expires_in = self.expires_in

        issued = self.issued.isoformat()

        expires = self.expires.isoformat()

        refresh_token = self.refresh_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "access_token": access_token,
                "token_type": token_type,
                "expires_in": expires_in,
                ".issued": issued,
                ".expires": expires,
            }
        )
        if refresh_token is not UNSET:
            field_dict["refresh_token"] = refresh_token

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        access_token = d.pop("access_token")

        token_type = d.pop("token_type")

        expires_in = d.pop("expires_in")

        issued = datetime.datetime.fromisoformat(d.pop(".issued"))

        expires = datetime.datetime.fromisoformat(d.pop(".expires"))

        refresh_token = d.pop("refresh_token", UNSET)

        token_model = cls(
            access_token=access_token,
            token_type=token_type,
            expires_in=expires_in,
            issued=issued,
            expires=expires,
            refresh_token=refresh_token,
        )

        token_model.additional_properties = d
        return token_model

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
