from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CdpTaskSessionCountersModel")


@_attrs_define
class CdpTaskSessionCountersModel:
    """CDP task sessions that ran within the policy session, grouped by the results of their sync sessions. A protected
    object is counted once per task session, so an object whose task session was restarted during the policy session
    contributes multiple counts. Only task sessions that match the current synchronization mode of the object (initial
    sync or incremental sync) are counted.

        Attributes:
            success_count (int | None | Unset): Number of task sessions whose sync sessions completed without warnings and
                errors.
            warning_count (int | None | Unset): Number of task sessions whose sync sessions had warnings but no errors.
            error_count (int | None | Unset): Number of task sessions that had at least one failed sync session.
    """

    success_count: int | None | Unset = UNSET
    warning_count: int | None | Unset = UNSET
    error_count: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success_count: int | None | Unset
        if isinstance(self.success_count, Unset):
            success_count = UNSET
        else:
            success_count = self.success_count

        warning_count: int | None | Unset
        if isinstance(self.warning_count, Unset):
            warning_count = UNSET
        else:
            warning_count = self.warning_count

        error_count: int | None | Unset
        if isinstance(self.error_count, Unset):
            error_count = UNSET
        else:
            error_count = self.error_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if success_count is not UNSET:
            field_dict["successCount"] = success_count
        if warning_count is not UNSET:
            field_dict["warningCount"] = warning_count
        if error_count is not UNSET:
            field_dict["errorCount"] = error_count

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_success_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        success_count = _parse_success_count(d.pop("successCount", UNSET))

        def _parse_warning_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        warning_count = _parse_warning_count(d.pop("warningCount", UNSET))

        def _parse_error_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        error_count = _parse_error_count(d.pop("errorCount", UNSET))

        cdp_task_session_counters_model = cls(
            success_count=success_count,
            warning_count=warning_count,
            error_count=error_count,
        )

        cdp_task_session_counters_model.additional_properties = d
        return cdp_task_session_counters_model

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
