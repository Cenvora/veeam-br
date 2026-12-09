from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.e_failback_mode_type import EFailbackModeType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReplicaSwitchoverSettingsModel")


@_attrs_define
class ReplicaSwitchoverSettingsModel:
    """Failback switchover settings for a replica awaiting switch to production.

    Attributes:
        type_ (EFailbackModeType): Failback mode type.
        scheduled_time (datetime.datetime | Unset): Date and time when Veeam Backup & Replication switches over to
            production. The property applies only if `type` is `Scheduled`.
    """

    type_: EFailbackModeType
    scheduled_time: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        scheduled_time: str | Unset = UNSET
        if not isinstance(self.scheduled_time, Unset):
            scheduled_time = self.scheduled_time.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if scheduled_time is not UNSET:
            field_dict["scheduledTime"] = scheduled_time

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = EFailbackModeType(d.pop("type"))

        _scheduled_time = d.pop("scheduledTime", UNSET)
        scheduled_time: datetime.datetime | Unset
        if isinstance(_scheduled_time, Unset):
            scheduled_time = UNSET
        else:
            scheduled_time = isoparse(_scheduled_time)

        replica_switchover_settings_model = cls(
            type_=type_,
            scheduled_time=scheduled_time,
        )

        replica_switchover_settings_model.additional_properties = d
        return replica_switchover_settings_model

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
