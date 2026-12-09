from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_postgre_sql_user_connection_type import EPostgreSQLUserConnectionType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpPostgreSQLSettingsModel")


@_attrs_define
class CdpPostgreSQLSettingsModel:
    """PostgreSQL application processing settings.

    Attributes:
        use_guest_credentials (bool): If `true`, Veeam Backup & Replication uses the credentials specified in the guest
            processing settings. If `false`, Veeam Backup & Replication uses the credentials specified in `credentialsId`.
        credentials_id (UUID | Unset): ID of the credentials record of a PostgreSQL superuser account. Veeam Backup &
            Replication uses the credentials if `useGuestCredentials` is `false`. To get the ID, run the [Get All
            Credentials](Credentials#operation/GetAllCreds) request.
        user_connection_type (EPostgreSQLUserConnectionType | Unset): Connection type for the PostgreSQL user.
    """

    use_guest_credentials: bool
    credentials_id: UUID | Unset = UNSET
    user_connection_type: EPostgreSQLUserConnectionType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        use_guest_credentials = self.use_guest_credentials

        credentials_id: str | Unset = UNSET
        if not isinstance(self.credentials_id, Unset):
            credentials_id = str(self.credentials_id)

        user_connection_type: str | Unset = UNSET
        if not isinstance(self.user_connection_type, Unset):
            user_connection_type = self.user_connection_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "useGuestCredentials": use_guest_credentials,
            }
        )
        if credentials_id is not UNSET:
            field_dict["credentialsId"] = credentials_id
        if user_connection_type is not UNSET:
            field_dict["userConnectionType"] = user_connection_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        use_guest_credentials = d.pop("useGuestCredentials")

        _credentials_id = d.pop("credentialsId", UNSET)
        credentials_id: UUID | Unset
        if isinstance(_credentials_id, Unset):
            credentials_id = UNSET
        else:
            credentials_id = UUID(_credentials_id)

        _user_connection_type = d.pop("userConnectionType", UNSET)
        user_connection_type: EPostgreSQLUserConnectionType | Unset
        if isinstance(_user_connection_type, Unset):
            user_connection_type = UNSET
        else:
            user_connection_type = EPostgreSQLUserConnectionType(_user_connection_type)

        cdp_postgre_sql_settings_model = cls(
            use_guest_credentials=use_guest_credentials,
            credentials_id=credentials_id,
            user_connection_type=user_connection_type,
        )

        cdp_postgre_sql_settings_model.additional_properties = d
        return cdp_postgre_sql_settings_model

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
