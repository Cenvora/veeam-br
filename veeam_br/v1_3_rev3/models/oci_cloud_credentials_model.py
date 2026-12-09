from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.e_cloud_credentials_type import ECloudCredentialsType
from ..types import UNSET, Unset

T = TypeVar("T", bound="OciCloudCredentialsModel")


@_attrs_define
class OciCloudCredentialsModel:
    """Credentials for an Oracle Cloud Infrastructure account.

    Attributes:
        id (UUID): ID of the cloud credentials record.
        type_ (ECloudCredentialsType): Cloud credentials type.
        connection_name (str): Name under which the account is shown in Veeam Backup & Replication.
        tenant_ocid (str): OCID of the Oracle Cloud Infrastructure tenancy.
        user_ocid (str): OCID of the Oracle Cloud Infrastructure user.
        fingerprint (str): Fingerprint of the API signing key.
        region (str): Default Oracle Cloud Infrastructure region for the account, as a lowercase region identifier (for
            example, `us-ashburn-1`). Operations that specify their own region, such as restore, use that region instead.
        s_3_key_configured (bool): If `true`, a customer secret key is configured for the account. If `false`, the
            account has no customer secret key.
        is_s3_credential_managed_by_vbr (bool): If `true`, Veeam Backup & Replication generated the customer secret key
            automatically. If `false`, the user provided the key. The value applies only if `s3KeyConfigured` is `true`.
        description (str | Unset): Description of the cloud credentials record.
        last_modified (datetime.datetime | Unset): Date and time when the cloud credentials record was last modified.
        unique_id (UUID | Unset): Unique ID that identifies the cloud credentials record.
        registration_token (UUID | Unset): Registration token of an edit. Used only in the `PUT
            /api/v1/cloudCredentials/{id}` request: the `resourceId` of the `OciAccountRegistration` session that a `POST
            /api/v1/cloudCredentials/oracleCloud/{id}/register` request for this account started, once the session has
            finished successfully. The token is valid for 30 minutes by default and can be used once. Never returned by a
            GET request or in a response.
    """

    id: UUID
    type_: ECloudCredentialsType
    connection_name: str
    tenant_ocid: str
    user_ocid: str
    fingerprint: str
    region: str
    s_3_key_configured: bool
    is_s3_credential_managed_by_vbr: bool
    description: str | Unset = UNSET
    last_modified: datetime.datetime | Unset = UNSET
    unique_id: UUID | Unset = UNSET
    registration_token: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        type_ = self.type_.value

        connection_name = self.connection_name

        tenant_ocid = self.tenant_ocid

        user_ocid = self.user_ocid

        fingerprint = self.fingerprint

        region = self.region

        s_3_key_configured = self.s_3_key_configured

        is_s3_credential_managed_by_vbr = self.is_s3_credential_managed_by_vbr

        description = self.description

        last_modified: str | Unset = UNSET
        if not isinstance(self.last_modified, Unset):
            last_modified = self.last_modified.isoformat()

        unique_id: str | Unset = UNSET
        if not isinstance(self.unique_id, Unset):
            unique_id = str(self.unique_id)

        registration_token: str | Unset = UNSET
        if not isinstance(self.registration_token, Unset):
            registration_token = str(self.registration_token)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "type": type_,
                "connectionName": connection_name,
                "tenantOcid": tenant_ocid,
                "userOcid": user_ocid,
                "fingerprint": fingerprint,
                "region": region,
                "s3KeyConfigured": s_3_key_configured,
                "isS3CredentialManagedByVbr": is_s3_credential_managed_by_vbr,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if last_modified is not UNSET:
            field_dict["lastModified"] = last_modified
        if unique_id is not UNSET:
            field_dict["uniqueId"] = unique_id
        if registration_token is not UNSET:
            field_dict["registrationToken"] = registration_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        type_ = ECloudCredentialsType(d.pop("type"))

        connection_name = d.pop("connectionName")

        tenant_ocid = d.pop("tenantOcid")

        user_ocid = d.pop("userOcid")

        fingerprint = d.pop("fingerprint")

        region = d.pop("region")

        s_3_key_configured = d.pop("s3KeyConfigured")

        is_s3_credential_managed_by_vbr = d.pop("isS3CredentialManagedByVbr")

        description = d.pop("description", UNSET)

        _last_modified = d.pop("lastModified", UNSET)
        last_modified: datetime.datetime | Unset
        if isinstance(_last_modified, Unset):
            last_modified = UNSET
        else:
            last_modified = isoparse(_last_modified)

        _unique_id = d.pop("uniqueId", UNSET)
        unique_id: UUID | Unset
        if isinstance(_unique_id, Unset):
            unique_id = UNSET
        else:
            unique_id = UUID(_unique_id)

        _registration_token = d.pop("registrationToken", UNSET)
        registration_token: UUID | Unset
        if isinstance(_registration_token, Unset):
            registration_token = UNSET
        else:
            registration_token = UUID(_registration_token)

        oci_cloud_credentials_model = cls(
            id=id,
            type_=type_,
            connection_name=connection_name,
            tenant_ocid=tenant_ocid,
            user_ocid=user_ocid,
            fingerprint=fingerprint,
            region=region,
            s_3_key_configured=s_3_key_configured,
            is_s3_credential_managed_by_vbr=is_s3_credential_managed_by_vbr,
            description=description,
            last_modified=last_modified,
            unique_id=unique_id,
            registration_token=registration_token,
        )

        oci_cloud_credentials_model.additional_properties = d
        return oci_cloud_credentials_model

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
