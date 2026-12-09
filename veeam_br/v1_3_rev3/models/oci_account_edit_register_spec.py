from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.oci_private_key_spec import OciPrivateKeySpec


T = TypeVar("T", bound="OciAccountEditRegisterSpec")


@_attrs_define
class OciAccountEditRegisterSpec:
    """New credentials of an existing Oracle Cloud Infrastructure account to validate before the account is edited. Every
    field is optional, and an omitted field keeps the value stored for the account. A `privateKey` without `passphrase`
    removes the stored passphrase.

        Attributes:
            tenant_ocid (str | Unset): OCID of the Oracle Cloud Infrastructure tenancy.
            user_ocid (str | Unset): OCID of the Oracle Cloud Infrastructure user.
            fingerprint (str | Unset): Fingerprint of the API signing key.
            region (str | Unset): Default Oracle Cloud Infrastructure region for the account, as a lowercase region
                identifier (for example, `us-ashburn-1`). Must be a region the tenancy is subscribed to. Operations that name
                their own region, such as a restore, use that region instead.
            private_key (OciPrivateKeySpec | Unset): Private API signing key of an Oracle Cloud Infrastructure account.
            access_key_id (str | Unset): Access key ID of the OCI S3 customer secret key used to access the Object Storage
                S3-compatible endpoint. Must be provided together with `secretAccessKey`, or omitted together with it. If both
                are omitted, the stored key is kept when the tenancy and the user stay the same.
            secret_access_key (str | Unset): Secret access key of the OCI S3 customer secret key. Must be provided together
                with `accessKeyId`, or omitted together with it.
    """

    tenant_ocid: str | Unset = UNSET
    user_ocid: str | Unset = UNSET
    fingerprint: str | Unset = UNSET
    region: str | Unset = UNSET
    private_key: OciPrivateKeySpec | Unset = UNSET
    access_key_id: str | Unset = UNSET
    secret_access_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tenant_ocid = self.tenant_ocid

        user_ocid = self.user_ocid

        fingerprint = self.fingerprint

        region = self.region

        private_key: dict[str, Any] | Unset = UNSET
        if not isinstance(self.private_key, Unset):
            private_key = self.private_key.to_dict()

        access_key_id = self.access_key_id

        secret_access_key = self.secret_access_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tenant_ocid is not UNSET:
            field_dict["tenantOcid"] = tenant_ocid
        if user_ocid is not UNSET:
            field_dict["userOcid"] = user_ocid
        if fingerprint is not UNSET:
            field_dict["fingerprint"] = fingerprint
        if region is not UNSET:
            field_dict["region"] = region
        if private_key is not UNSET:
            field_dict["privateKey"] = private_key
        if access_key_id is not UNSET:
            field_dict["accessKeyId"] = access_key_id
        if secret_access_key is not UNSET:
            field_dict["secretAccessKey"] = secret_access_key

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.oci_private_key_spec import OciPrivateKeySpec

        d = dict(src_dict)
        tenant_ocid = d.pop("tenantOcid", UNSET)

        user_ocid = d.pop("userOcid", UNSET)

        fingerprint = d.pop("fingerprint", UNSET)

        region = d.pop("region", UNSET)

        _private_key = d.pop("privateKey", UNSET)
        private_key: OciPrivateKeySpec | Unset
        if isinstance(_private_key, Unset):
            private_key = UNSET
        else:
            private_key = OciPrivateKeySpec.from_dict(_private_key)

        access_key_id = d.pop("accessKeyId", UNSET)

        secret_access_key = d.pop("secretAccessKey", UNSET)

        oci_account_edit_register_spec = cls(
            tenant_ocid=tenant_ocid,
            user_ocid=user_ocid,
            fingerprint=fingerprint,
            region=region,
            private_key=private_key,
            access_key_id=access_key_id,
            secret_access_key=secret_access_key,
        )

        oci_account_edit_register_spec.additional_properties = d
        return oci_account_edit_register_spec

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
