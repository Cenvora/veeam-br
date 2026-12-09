from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_flr_item_state_type import EFlrItemStateType

T = TypeVar("T", bound="FlrSearchForResultFiltrationModel")


@_attrs_define
class FlrSearchForResultFiltrationModel:
    """Search result filter settings.

    Attributes:
        item_states (list[EFlrItemStateType]): Filters items by their states.
    """

    item_states: list[EFlrItemStateType]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        item_states = []
        for item_states_item_data in self.item_states:
            item_states_item = item_states_item_data.value
            item_states.append(item_states_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "itemStates": item_states,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        item_states = []
        _item_states = d.pop("itemStates")
        for item_states_item_data in _item_states:
            item_states_item = EFlrItemStateType(item_states_item_data)

            item_states.append(item_states_item)

        flr_search_for_result_filtration_model = cls(
            item_states=item_states,
        )

        flr_search_for_result_filtration_model.additional_properties = d
        return flr_search_for_result_filtration_model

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
