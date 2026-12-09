from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.e_dcc_event import EDccEvent
from ..models.e_dcc_event_type import EDccEventType
from ..models.e_session_result import ESessionResult

T = TypeVar("T", bound="DccEventModel")


@_attrs_define
class DccEventModel:
    """DataAI Command Platform event.

    Attributes:
        id (UUID): Event ID.
        event_time_utc (datetime.datetime): Date and time of the event, in UTC.
        type_ (EDccEventType): Type of the DataAI Command Platform event.
        status (ESessionResult): Result status.
        dcc_event (EDccEvent): DataAI Command Platform event.
        details (str): Event description. For the `ConnectionLost` event, the description contains the reason why the
            connection was lost. For the `ConnectionRestored` event, the description is empty.
    """

    id: UUID
    event_time_utc: datetime.datetime
    type_: EDccEventType
    status: ESessionResult
    dcc_event: EDccEvent
    details: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        event_time_utc = self.event_time_utc.isoformat()

        type_ = self.type_.value

        status = self.status.value

        dcc_event = self.dcc_event.value

        details = self.details

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "eventTimeUtc": event_time_utc,
                "type": type_,
                "status": status,
                "dccEvent": dcc_event,
                "details": details,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        event_time_utc = isoparse(d.pop("eventTimeUtc"))

        type_ = EDccEventType(d.pop("type"))

        status = ESessionResult(d.pop("status"))

        dcc_event = EDccEvent(d.pop("dccEvent"))

        details = d.pop("details")

        dcc_event_model = cls(
            id=id,
            event_time_utc=event_time_utc,
            type_=type_,
            status=status,
            dcc_event=dcc_event,
            details=details,
        )

        dcc_event_model.additional_properties = d
        return dcc_event_model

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
