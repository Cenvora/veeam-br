from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DellDataDomainRepositoryAdvancedSettingsModel")


@_attrs_define
class DellDataDomainRepositoryAdvancedSettingsModel:
    """Advanced settings for the Dell Data Domain repository.

    Attributes:
        decompress_before_storing (bool | Unset): If `true`, Veeam Backup & Replication decompresses backup data blocks
            before storing to improve deduplication ratios.
    """

    decompress_before_storing: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        decompress_before_storing = self.decompress_before_storing

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if decompress_before_storing is not UNSET:
            field_dict["decompressBeforeStoring"] = decompress_before_storing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        decompress_before_storing = d.pop("decompressBeforeStoring", UNSET)

        dell_data_domain_repository_advanced_settings_model = cls(
            decompress_before_storing=decompress_before_storing,
        )

        dell_data_domain_repository_advanced_settings_model.additional_properties = d
        return dell_data_domain_repository_advanced_settings_model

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
