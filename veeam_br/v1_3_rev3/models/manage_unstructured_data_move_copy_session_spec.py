from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_unstructured_data_move_copy_session_action import (
    EUnstructuredDataMoveCopySessionAction,
)

T = TypeVar("T", bound="ManageUnstructuredDataMoveCopySessionSpec")


@_attrs_define
class ManageUnstructuredDataMoveCopySessionSpec:
    """Settings for managing a failed copy session of unstructured data backups.

    Attributes:
        action (EUnstructuredDataMoveCopySessionAction): Action to perform on a failed copy session of unstructured data
            backups.
    """

    action: EUnstructuredDataMoveCopySessionAction
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action = self.action.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "action": action,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        action = EUnstructuredDataMoveCopySessionAction(d.pop("action"))

        manage_unstructured_data_move_copy_session_spec = cls(
            action=action,
        )

        manage_unstructured_data_move_copy_session_spec.additional_properties = d
        return manage_unstructured_data_move_copy_session_spec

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
