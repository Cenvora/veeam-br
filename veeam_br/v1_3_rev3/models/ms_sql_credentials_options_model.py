from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_backup_policy_object_model import (
        ApplicationBackupPolicyObjectModel,
    )


T = TypeVar("T", bound="MsSqlCredentialsOptionsModel")


@_attrs_define
class MsSqlCredentialsOptionsModel:
    """Credentials used for a Microsoft SQL Server instance. Veeam Backup & Replication identifies the instance by
    `object.id`, which is the ID of the discovered plug-in entity: the same ID that `databases.includes` contains for
    the instance. Veeam Backup & Replication ignores the other properties of `object` and rejects objects that are not
    Microsoft SQL Server instances within the policy scope.

        Attributes:
            object_ (ApplicationBackupPolicyObjectModel): Inventory object of an application backup policy: an object of the
                backup scope, or an object that has its own credentials or processing options. In requests, Veeam Backup &
                Replication identifies the object by `id` and ignores `type`. The response always contains `type`.
            credentials_id (UUID): ID of the credentials record used to connect to the instance. Specify standard
                credentials of a Microsoft Windows account or a Microsoft SQL Server account. Veeam Backup & Replication rejects
                SSH credentials. To get the ID, run the [Get All Credentials](Credentials#operation/GetAllCreds) request.
            use_sql_server_authentication (bool | Unset): If `true`, the credentials are used for Microsoft SQL Server
                authentication when connecting to the instance. If `false`, Windows authentication is used. If omitted, the
                default value is used.
    """

    object_: ApplicationBackupPolicyObjectModel
    credentials_id: UUID
    use_sql_server_authentication: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.to_dict()

        credentials_id = str(self.credentials_id)

        use_sql_server_authentication = self.use_sql_server_authentication

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "credentialsId": credentials_id,
            }
        )
        if use_sql_server_authentication is not UNSET:
            field_dict["useSqlServerAuthentication"] = use_sql_server_authentication

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.application_backup_policy_object_model import (
            ApplicationBackupPolicyObjectModel,
        )

        d = dict(src_dict)
        object_ = ApplicationBackupPolicyObjectModel.from_dict(d.pop("object"))

        credentials_id = UUID(d.pop("credentialsId"))

        use_sql_server_authentication = d.pop("useSqlServerAuthentication", UNSET)

        ms_sql_credentials_options_model = cls(
            object_=object_,
            credentials_id=credentials_id,
            use_sql_server_authentication=use_sql_server_authentication,
        )

        ms_sql_credentials_options_model.additional_properties = d
        return ms_sql_credentials_options_model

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
