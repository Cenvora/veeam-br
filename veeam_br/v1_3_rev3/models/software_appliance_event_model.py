from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_software_appliance_event_severity import ESoftwareApplianceEventSeverity
from ..types import UNSET, Unset

T = TypeVar("T", bound="SoftwareApplianceEventModel")


@_attrs_define
class SoftwareApplianceEventModel:
    """Veeam Software Appliance event.

    Attributes:
        id (UUID | Unset): Event ID.
        name (str | Unset): Event name. The name includes the host name of the appliance that produced the event.
        description (str | Unset): Event description.
        creation_time (datetime.datetime | Unset): Date and time when the event occurred on the appliance.
        created_by (str | Unset): User that initiated the event. The value is empty for events that the appliance
            generates on its own, such as storage consumption alerts or automatic account lock.
        received_time (datetime.datetime | Unset): Date and time when Veeam Backup & Replication received the event from
            the appliance.
        severity (ESoftwareApplianceEventSeverity | Unset): Severity of the Veeam Software Appliance event.

            | Enum Value | Description |
            |---|---|
            | Info | Informational event. |
            | Warning | Event that requires attention, such as a storage consumption alert. |
    """

    id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    description: str | Unset = UNSET
    creation_time: datetime.datetime | Unset = UNSET
    created_by: str | Unset = UNSET
    received_time: datetime.datetime | Unset = UNSET
    severity: ESoftwareApplianceEventSeverity | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name = self.name

        description = self.description

        creation_time: str | Unset = UNSET
        if not isinstance(self.creation_time, Unset):
            creation_time = self.creation_time.isoformat()

        created_by = self.created_by

        received_time: str | Unset = UNSET
        if not isinstance(self.received_time, Unset):
            received_time = self.received_time.isoformat()

        severity: str | Unset = UNSET
        if not isinstance(self.severity, Unset):
            severity = self.severity.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if creation_time is not UNSET:
            field_dict["creationTime"] = creation_time
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if received_time is not UNSET:
            field_dict["receivedTime"] = received_time
        if severity is not UNSET:
            field_dict["severity"] = severity

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        name = d.pop("name", UNSET)

        description = d.pop("description", UNSET)

        _creation_time = d.pop("creationTime", UNSET)
        creation_time: datetime.datetime | Unset
        if isinstance(_creation_time, Unset):
            creation_time = UNSET
        else:
            creation_time = datetime.datetime.fromisoformat(_creation_time)

        created_by = d.pop("createdBy", UNSET)

        _received_time = d.pop("receivedTime", UNSET)
        received_time: datetime.datetime | Unset
        if isinstance(_received_time, Unset):
            received_time = UNSET
        else:
            received_time = datetime.datetime.fromisoformat(_received_time)

        _severity = d.pop("severity", UNSET)
        severity: ESoftwareApplianceEventSeverity | Unset
        if isinstance(_severity, Unset):
            severity = UNSET
        else:
            severity = ESoftwareApplianceEventSeverity(_severity)

        software_appliance_event_model = cls(
            id=id,
            name=name,
            description=description,
            creation_time=creation_time,
            created_by=created_by,
            received_time=received_time,
            severity=severity,
        )

        software_appliance_event_model.additional_properties = d
        return software_appliance_event_model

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
