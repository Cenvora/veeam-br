from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_object_model import AgentObjectModel


T = TypeVar("T", bound="UniversalCdpPolicyMachinesModel")


@_attrs_define
class UniversalCdpPolicyMachinesModel:
    """Included and excluded machines for the Universal CDP policy.

    Attributes:
        includes (list[AgentObjectModel]): Array of protection groups and discovered computers processed by the
            Universal CDP policy.
        excludes (list[AgentObjectModel] | Unset): Array of discovered computers excluded from the Universal CDP policy.
    """

    includes: list[AgentObjectModel]
    excludes: list[AgentObjectModel] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        includes = []
        for includes_item_data in self.includes:
            includes_item = includes_item_data.to_dict()
            includes.append(includes_item)

        excludes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.excludes, Unset):
            excludes = []
            for excludes_item_data in self.excludes:
                excludes_item = excludes_item_data.to_dict()
                excludes.append(excludes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "includes": includes,
            }
        )
        if excludes is not UNSET:
            field_dict["excludes"] = excludes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_object_model import AgentObjectModel

        d = dict(src_dict)
        includes = []
        _includes = d.pop("includes")
        for includes_item_data in _includes:
            includes_item = AgentObjectModel.from_dict(includes_item_data)

            includes.append(includes_item)

        _excludes = d.pop("excludes", UNSET)
        excludes: list[AgentObjectModel] | Unset = UNSET
        if _excludes is not UNSET:
            excludes = []
            for excludes_item_data in _excludes:
                excludes_item = AgentObjectModel.from_dict(excludes_item_data)

                excludes.append(excludes_item)

        universal_cdp_policy_machines_model = cls(
            includes=includes,
            excludes=excludes,
        )

        universal_cdp_policy_machines_model.additional_properties = d
        return universal_cdp_policy_machines_model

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
