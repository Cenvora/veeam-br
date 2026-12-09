from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_authorization_request_entity_type import EAuthorizationRequestEntityType
from ..models.e_authorization_request_state import EAuthorizationRequestState
from ..types import UNSET, Unset

T = TypeVar("T", bound="AuthorizationRequestModel")


@_attrs_define
class AuthorizationRequestModel:
    """Four-eyes authorization approval request.

    Attributes:
        id (UUID): Approval request ID.
        name (str): Approval request name.
        state (EAuthorizationRequestState): Approval request state.
        creation_time (datetime.datetime): Date and time when the approval request was created.
        created_by (str): User that initiated the approval request.
        operation_id (int): ID of the four-eyes authorization operation. The ID matches the operation ID of the related
            syslog event 42402.
        description (str | Unset): Approval request details in plain text.
        expiration_time (datetime.datetime | Unset): Date and time when the approval request expires.
        last_changed_time (datetime.datetime | Unset): Date and time when the approval request was last changed.
        last_changed_by (str | Unset): User that last changed the approval request.
        entity_type (EAuthorizationRequestEntityType | Unset): Type of the entity that the approval request relates to.
    """

    id: UUID
    name: str
    state: EAuthorizationRequestState
    creation_time: datetime.datetime
    created_by: str
    operation_id: int
    description: str | Unset = UNSET
    expiration_time: datetime.datetime | Unset = UNSET
    last_changed_time: datetime.datetime | Unset = UNSET
    last_changed_by: str | Unset = UNSET
    entity_type: EAuthorizationRequestEntityType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        state = self.state.value

        creation_time = self.creation_time.isoformat()

        created_by = self.created_by

        operation_id = self.operation_id

        description = self.description

        expiration_time: str | Unset = UNSET
        if not isinstance(self.expiration_time, Unset):
            expiration_time = self.expiration_time.isoformat()

        last_changed_time: str | Unset = UNSET
        if not isinstance(self.last_changed_time, Unset):
            last_changed_time = self.last_changed_time.isoformat()

        last_changed_by = self.last_changed_by

        entity_type: str | Unset = UNSET
        if not isinstance(self.entity_type, Unset):
            entity_type = self.entity_type.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "state": state,
                "creationTime": creation_time,
                "createdBy": created_by,
                "operationId": operation_id,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if expiration_time is not UNSET:
            field_dict["expirationTime"] = expiration_time
        if last_changed_time is not UNSET:
            field_dict["lastChangedTime"] = last_changed_time
        if last_changed_by is not UNSET:
            field_dict["lastChangedBy"] = last_changed_by
        if entity_type is not UNSET:
            field_dict["entityType"] = entity_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        state = EAuthorizationRequestState(d.pop("state"))

        creation_time = datetime.datetime.fromisoformat(d.pop("creationTime"))

        created_by = d.pop("createdBy")

        operation_id = d.pop("operationId")

        description = d.pop("description", UNSET)

        _expiration_time = d.pop("expirationTime", UNSET)
        expiration_time: datetime.datetime | Unset
        if isinstance(_expiration_time, Unset):
            expiration_time = UNSET
        else:
            expiration_time = datetime.datetime.fromisoformat(_expiration_time)

        _last_changed_time = d.pop("lastChangedTime", UNSET)
        last_changed_time: datetime.datetime | Unset
        if isinstance(_last_changed_time, Unset):
            last_changed_time = UNSET
        else:
            last_changed_time = datetime.datetime.fromisoformat(_last_changed_time)

        last_changed_by = d.pop("lastChangedBy", UNSET)

        _entity_type = d.pop("entityType", UNSET)
        entity_type: EAuthorizationRequestEntityType | Unset
        if isinstance(_entity_type, Unset):
            entity_type = UNSET
        else:
            entity_type = EAuthorizationRequestEntityType(_entity_type)

        authorization_request_model = cls(
            id=id,
            name=name,
            state=state,
            creation_time=creation_time,
            created_by=created_by,
            operation_id=operation_id,
            description=description,
            expiration_time=expiration_time,
            last_changed_time=last_changed_time,
            last_changed_by=last_changed_by,
            entity_type=entity_type,
        )

        authorization_request_model.additional_properties = d
        return authorization_request_model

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
