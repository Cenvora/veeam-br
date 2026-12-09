from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.application_backup_policy_object_model import (
        ApplicationBackupPolicyObjectModel,
    )


T = TypeVar("T", bound="SapHanaCredentialsOptionsModel")


@_attrs_define
class SapHanaCredentialsOptionsModel:
    """Credentials used for an SAP HANA system. Veeam Backup & Replication identifies the system by `object.id`, which is
    the ID of the discovered plug-in entity: the same ID that `databases.includes` contains for the system. Veeam Backup
    & Replication ignores the other properties of `object` and rejects objects that are not SAP HANA systems within the
    policy scope.

        Attributes:
            object_ (ApplicationBackupPolicyObjectModel): Inventory object of an application backup policy: an object of the
                backup scope, or an object that has its own credentials or processing options. In requests, Veeam Backup &
                Replication identifies the object by `id` and ignores `type`. The response always contains `type`.
            ssh_credentials_id (UUID): ID of the credentials record of the OS account used to connect to the host over SSH.
                To get the ID, run the [Get All Credentials](Credentials#operation/GetAllCreds) request.
            backup_user_credentials_id (UUID): ID of the SAP HANA backup user credentials. To get the ID, run the [Get All
                Credentials](Credentials#operation/GetAllCreds) request.
    """

    object_: ApplicationBackupPolicyObjectModel
    ssh_credentials_id: UUID
    backup_user_credentials_id: UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.to_dict()

        ssh_credentials_id = str(self.ssh_credentials_id)

        backup_user_credentials_id = str(self.backup_user_credentials_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "sshCredentialsId": ssh_credentials_id,
                "backupUserCredentialsId": backup_user_credentials_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.application_backup_policy_object_model import (
            ApplicationBackupPolicyObjectModel,
        )

        d = dict(src_dict)
        object_ = ApplicationBackupPolicyObjectModel.from_dict(d.pop("object"))

        ssh_credentials_id = UUID(d.pop("sshCredentialsId"))

        backup_user_credentials_id = UUID(d.pop("backupUserCredentialsId"))

        sap_hana_credentials_options_model = cls(
            object_=object_,
            ssh_credentials_id=ssh_credentials_id,
            backup_user_credentials_id=backup_user_credentials_id,
        )

        sap_hana_credentials_options_model.additional_properties = d
        return sap_hana_credentials_options_model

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
