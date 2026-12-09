from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.oci_private_key_spec import OciPrivateKeySpec


T = TypeVar("T", bound="OciAccountRegisterSpec")


@_attrs_define
class OciAccountRegisterSpec:
    """Credentials of an Oracle Cloud Infrastructure account to validate before the account is added.

    Attributes:
        tenant_ocid (str): OCID of the Oracle Cloud Infrastructure tenancy.
        user_ocid (str): OCID of the Oracle Cloud Infrastructure user.
        fingerprint (str): Fingerprint of the API signing key.
        region (str): Default Oracle Cloud Infrastructure region for the account, as a lowercase region identifier (for
            example, `us-ashburn-1`). Must be a region the tenancy is subscribed to. Operations that name their own region,
            such as a restore, use that region instead.
        private_key (OciPrivateKeySpec): Private API signing key of an Oracle Cloud Infrastructure account.
        access_key_id (str | Unset): Access key ID of the OCI S3 customer secret key used to access the Object Storage
            S3-compatible endpoint. Must be provided together with `secretAccessKey`, or omitted together with it. If both
            are omitted, a new customer secret key is created and validated automatically.
        secret_access_key (str | Unset): Secret access key of the OCI S3 customer secret key. Must be provided together
            with `accessKeyId`, or omitted together with it.
    """

    tenant_ocid: str
    user_ocid: str
    fingerprint: str
    region: str
    private_key: OciPrivateKeySpec
    access_key_id: str | Unset = UNSET
    secret_access_key: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tenant_ocid = self.tenant_ocid

        user_ocid = self.user_ocid

        fingerprint = self.fingerprint

        region = self.region

        private_key = self.private_key.to_dict()

        access_key_id = self.access_key_id

        secret_access_key = self.secret_access_key

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tenantOcid": tenant_ocid,
                "userOcid": user_ocid,
                "fingerprint": fingerprint,
                "region": region,
                "privateKey": private_key,
            }
        )
        if access_key_id is not UNSET:
            field_dict["accessKeyId"] = access_key_id
        if secret_access_key is not UNSET:
            field_dict["secretAccessKey"] = secret_access_key

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.oci_private_key_spec import OciPrivateKeySpec

        d = dict(src_dict)
        tenant_ocid = d.pop("tenantOcid")

        user_ocid = d.pop("userOcid")

        fingerprint = d.pop("fingerprint")

        region = d.pop("region")

        private_key = OciPrivateKeySpec.from_dict(d.pop("privateKey"))

        access_key_id = d.pop("accessKeyId", UNSET)

        secret_access_key = d.pop("secretAccessKey", UNSET)

        oci_account_register_spec = cls(
            tenant_ocid=tenant_ocid,
            user_ocid=user_ocid,
            fingerprint=fingerprint,
            region=region,
            private_key=private_key,
            access_key_id=access_key_id,
            secret_access_key=secret_access_key,
        )

        oci_account_register_spec.additional_properties = d
        return oci_account_register_spec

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
