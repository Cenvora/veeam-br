from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OciPrivateKeySpec")


@_attrs_define
class OciPrivateKeySpec:
    """Private API signing key of an Oracle Cloud Infrastructure account.

    Attributes:
        pem (str): PEM-encoded private API signing key.
        passphrase (str | Unset): Passphrase that decrypts the private key specified in `pem`. If the key is not
            encrypted, omit this property. Keys generated in the Oracle Cloud Infrastructure Console are not encrypted. If
            you specify the property, the value must not be empty.
    """

    pem: str
    passphrase: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        pem = self.pem

        passphrase = self.passphrase

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "pem": pem,
            }
        )
        if passphrase is not UNSET:
            field_dict["passphrase"] = passphrase

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        pem = d.pop("pem")

        passphrase = d.pop("passphrase", UNSET)

        oci_private_key_spec = cls(
            pem=pem,
            passphrase=passphrase,
        )

        oci_private_key_spec.additional_properties = d
        return oci_private_key_spec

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
