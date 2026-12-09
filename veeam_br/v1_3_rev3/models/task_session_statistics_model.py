from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_task_session_type import ETaskSessionType

T = TypeVar("T", bound="TaskSessionStatisticsModel")


@_attrs_define
class TaskSessionStatisticsModel:
    """Statistics of the task session.

    Attributes:
        task_session_id (UUID): Task session ID.
        session_id (UUID): ID of the parent session.
        type_ (ETaskSessionType): Task session type.
    """

    task_session_id: UUID
    session_id: UUID
    type_: ETaskSessionType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        task_session_id = str(self.task_session_id)

        session_id = str(self.session_id)

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "taskSessionId": task_session_id,
                "sessionId": session_id,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        task_session_id = UUID(d.pop("taskSessionId"))

        session_id = UUID(d.pop("sessionId"))

        type_ = ETaskSessionType(d.pop("type"))

        task_session_statistics_model = cls(
            task_session_id=task_session_id,
            session_id=session_id,
            type_=type_,
        )

        task_session_statistics_model.additional_properties = d
        return task_session_statistics_model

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
