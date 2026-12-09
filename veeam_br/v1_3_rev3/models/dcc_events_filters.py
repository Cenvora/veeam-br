from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_dcc_event import EDccEvent
from ..models.e_dcc_event_type import EDccEventType
from ..models.e_dcc_events_filters_order_column import EDccEventsFiltersOrderColumn
from ..models.e_session_result import ESessionResult
from ..types import UNSET, Unset

T = TypeVar("T", bound="DccEventsFilters")


@_attrs_define
class DccEventsFilters:
    """Filters for DataAI Command Platform events.

    Attributes:
        skip (int | Unset): Number of events to skip.
        limit (int | Unset): Maximum number of events to return.
        order_column (EDccEventsFiltersOrderColumn | Unset): Sorts DataAI Command Platform events by one of the event
            parameters.
        order_asc (bool | Unset): If `true`, sorts events in ascending order by the `orderColumn` parameter.
        type_filter (list[EDccEventType] | Unset): Filters events by event type.
        status_filter (list[ESessionResult] | Unset): Filters events by status.
        dcc_event_filter (list[EDccEvent] | Unset): Filters events by DataAI Command Platform event.
        event_after_time_utc_filter (datetime.datetime | Unset): Returns events that occurred after the specified time,
            in UTC.
        event_before_time_utc_filter (datetime.datetime | Unset): Returns events that occurred before the specified
            time, in UTC.
        details_filter (str | Unset): Filters events by the `detailsFilter` pattern. The pattern can match the event
            details. To substitute one or more characters, use the asterisk (*) character at the beginning, at the end or
            both.
    """

    skip: int | Unset = UNSET
    limit: int | Unset = UNSET
    order_column: EDccEventsFiltersOrderColumn | Unset = UNSET
    order_asc: bool | Unset = UNSET
    type_filter: list[EDccEventType] | Unset = UNSET
    status_filter: list[ESessionResult] | Unset = UNSET
    dcc_event_filter: list[EDccEvent] | Unset = UNSET
    event_after_time_utc_filter: datetime.datetime | Unset = UNSET
    event_before_time_utc_filter: datetime.datetime | Unset = UNSET
    details_filter: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skip = self.skip

        limit = self.limit

        order_column: str | Unset = UNSET
        if not isinstance(self.order_column, Unset):
            order_column = self.order_column.value

        order_asc = self.order_asc

        type_filter: list[str] | Unset = UNSET
        if not isinstance(self.type_filter, Unset):
            type_filter = []
            for type_filter_item_data in self.type_filter:
                type_filter_item = type_filter_item_data.value
                type_filter.append(type_filter_item)

        status_filter: list[str] | Unset = UNSET
        if not isinstance(self.status_filter, Unset):
            status_filter = []
            for status_filter_item_data in self.status_filter:
                status_filter_item = status_filter_item_data.value
                status_filter.append(status_filter_item)

        dcc_event_filter: list[str] | Unset = UNSET
        if not isinstance(self.dcc_event_filter, Unset):
            dcc_event_filter = []
            for dcc_event_filter_item_data in self.dcc_event_filter:
                dcc_event_filter_item = dcc_event_filter_item_data.value
                dcc_event_filter.append(dcc_event_filter_item)

        event_after_time_utc_filter: str | Unset = UNSET
        if not isinstance(self.event_after_time_utc_filter, Unset):
            event_after_time_utc_filter = self.event_after_time_utc_filter.isoformat()

        event_before_time_utc_filter: str | Unset = UNSET
        if not isinstance(self.event_before_time_utc_filter, Unset):
            event_before_time_utc_filter = self.event_before_time_utc_filter.isoformat()

        details_filter = self.details_filter

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if skip is not UNSET:
            field_dict["skip"] = skip
        if limit is not UNSET:
            field_dict["limit"] = limit
        if order_column is not UNSET:
            field_dict["orderColumn"] = order_column
        if order_asc is not UNSET:
            field_dict["orderAsc"] = order_asc
        if type_filter is not UNSET:
            field_dict["typeFilter"] = type_filter
        if status_filter is not UNSET:
            field_dict["statusFilter"] = status_filter
        if dcc_event_filter is not UNSET:
            field_dict["dccEventFilter"] = dcc_event_filter
        if event_after_time_utc_filter is not UNSET:
            field_dict["eventAfterTimeUtcFilter"] = event_after_time_utc_filter
        if event_before_time_utc_filter is not UNSET:
            field_dict["eventBeforeTimeUtcFilter"] = event_before_time_utc_filter
        if details_filter is not UNSET:
            field_dict["detailsFilter"] = details_filter

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        _order_column = d.pop("orderColumn", UNSET)
        order_column: EDccEventsFiltersOrderColumn | Unset
        if isinstance(_order_column, Unset):
            order_column = UNSET
        else:
            order_column = EDccEventsFiltersOrderColumn(_order_column)

        order_asc = d.pop("orderAsc", UNSET)

        _type_filter = d.pop("typeFilter", UNSET)
        type_filter: list[EDccEventType] | Unset = UNSET
        if _type_filter is not UNSET:
            type_filter = []
            for type_filter_item_data in _type_filter:
                type_filter_item = EDccEventType(type_filter_item_data)

                type_filter.append(type_filter_item)

        _status_filter = d.pop("statusFilter", UNSET)
        status_filter: list[ESessionResult] | Unset = UNSET
        if _status_filter is not UNSET:
            status_filter = []
            for status_filter_item_data in _status_filter:
                status_filter_item = ESessionResult(status_filter_item_data)

                status_filter.append(status_filter_item)

        _dcc_event_filter = d.pop("dccEventFilter", UNSET)
        dcc_event_filter: list[EDccEvent] | Unset = UNSET
        if _dcc_event_filter is not UNSET:
            dcc_event_filter = []
            for dcc_event_filter_item_data in _dcc_event_filter:
                dcc_event_filter_item = EDccEvent(dcc_event_filter_item_data)

                dcc_event_filter.append(dcc_event_filter_item)

        _event_after_time_utc_filter = d.pop("eventAfterTimeUtcFilter", UNSET)
        event_after_time_utc_filter: datetime.datetime | Unset
        if isinstance(_event_after_time_utc_filter, Unset):
            event_after_time_utc_filter = UNSET
        else:
            event_after_time_utc_filter = datetime.datetime.fromisoformat(
                _event_after_time_utc_filter
            )

        _event_before_time_utc_filter = d.pop("eventBeforeTimeUtcFilter", UNSET)
        event_before_time_utc_filter: datetime.datetime | Unset
        if isinstance(_event_before_time_utc_filter, Unset):
            event_before_time_utc_filter = UNSET
        else:
            event_before_time_utc_filter = datetime.datetime.fromisoformat(
                _event_before_time_utc_filter
            )

        details_filter = d.pop("detailsFilter", UNSET)

        dcc_events_filters = cls(
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            type_filter=type_filter,
            status_filter=status_filter,
            dcc_event_filter=dcc_event_filter,
            event_after_time_utc_filter=event_after_time_utc_filter,
            event_before_time_utc_filter=event_before_time_utc_filter,
            details_filter=details_filter,
        )

        dcc_events_filters.additional_properties = d
        return dcc_events_filters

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
