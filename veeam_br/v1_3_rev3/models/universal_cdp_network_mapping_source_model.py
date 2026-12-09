from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_universal_cdp_network_mapping_source_type import (
    EUniversalCdpNetworkMappingSourceType,
)

T = TypeVar("T", bound="UniversalCdpNetworkMappingSourceModel")


@_attrs_define
class UniversalCdpNetworkMappingSourceModel:
    """Source networks of a Universal CDP network mapping rule.

    Attributes:
        type_ (EUniversalCdpNetworkMappingSourceType): Type of a Universal CDP network mapping source.
    """

    type_: EUniversalCdpNetworkMappingSourceType
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = EUniversalCdpNetworkMappingSourceType(d.pop("type"))

        universal_cdp_network_mapping_source_model = cls(
            type_=type_,
        )

        universal_cdp_network_mapping_source_model.additional_properties = d
        return universal_cdp_network_mapping_source_model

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
