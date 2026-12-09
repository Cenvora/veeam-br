from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.application_secret_details_model import ApplicationSecretDetailsModel
    from ..models.role_model import RoleModel


T = TypeVar("T", bound="ApplicationModel")


@_attrs_define
class ApplicationModel:
    """Registered application. If the application has a client secret, the `secretDetails` property contains details on the
    secret. The response never contains the secret itself.

        Attributes:
            id (UUID): Application ID.
            client_id (str): Client ID of the application. Veeam Backup & Replication generates the client ID when the
                application is registered, and the client ID does not change. To get an access token, the application runs the
                [Get Access Token](Login#operation/CreateToken) request with the `client_credentials` grant type and
                authenticates with the client ID and client secret.
            name (str): Application name.
            owner (str): Name of the user who registered the application.
            roles (list[RoleModel]): Array of roles assigned to the application.
            creation_time (datetime.datetime): Date and time when the application was registered.
            description (str | Unset): Application description.
            secret_details (ApplicationSecretDetailsModel | Unset): Client secret details. The details do not contain the
                secret itself. The secret is returned only once, in the response of the [Set Application
                Secret](Applications#operation/SetApplicationSecret) request.
    """

    id: UUID
    client_id: str
    name: str
    owner: str
    roles: list[RoleModel]
    creation_time: datetime.datetime
    description: str | Unset = UNSET
    secret_details: ApplicationSecretDetailsModel | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        client_id = self.client_id

        name = self.name

        owner = self.owner

        roles = []
        for roles_item_data in self.roles:
            roles_item = roles_item_data.to_dict()
            roles.append(roles_item)

        creation_time = self.creation_time.isoformat()

        description = self.description

        secret_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.secret_details, Unset):
            secret_details = self.secret_details.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "clientId": client_id,
                "name": name,
                "owner": owner,
                "roles": roles,
                "creationTime": creation_time,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if secret_details is not UNSET:
            field_dict["secretDetails"] = secret_details

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.application_secret_details_model import (
            ApplicationSecretDetailsModel,
        )
        from ..models.role_model import RoleModel

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        client_id = d.pop("clientId")

        name = d.pop("name")

        owner = d.pop("owner")

        roles = []
        _roles = d.pop("roles")
        for roles_item_data in _roles:
            roles_item = RoleModel.from_dict(roles_item_data)

            roles.append(roles_item)

        creation_time = datetime.datetime.fromisoformat(d.pop("creationTime"))

        description = d.pop("description", UNSET)

        _secret_details = d.pop("secretDetails", UNSET)
        secret_details: ApplicationSecretDetailsModel | Unset
        if isinstance(_secret_details, Unset):
            secret_details = UNSET
        else:
            secret_details = ApplicationSecretDetailsModel.from_dict(_secret_details)

        application_model = cls(
            id=id,
            client_id=client_id,
            name=name,
            owner=owner,
            roles=roles,
            creation_time=creation_time,
            description=description,
            secret_details=secret_details,
        )

        application_model.additional_properties = d
        return application_model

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
