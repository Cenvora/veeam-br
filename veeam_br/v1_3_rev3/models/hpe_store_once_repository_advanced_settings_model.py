from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="HPEStoreOnceRepositoryAdvancedSettingsModel")


@_attrs_define
class HPEStoreOnceRepositoryAdvancedSettingsModel:
    """Advanced settings for the HPE StoreOnce repository.

    Attributes:
        align_data_blocks (bool | Unset): If `true`, Veeam Backup & Replication aligns VM data saved to a backup file at
            a 4 KB block boundary.
        decompress_before_storing (bool | Unset): If `true`, Veeam Backup & Replication decompresses backup data blocks
            before storing to improve deduplication ratios.
    """

    align_data_blocks: bool | Unset = UNSET
    decompress_before_storing: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        align_data_blocks = self.align_data_blocks

        decompress_before_storing = self.decompress_before_storing

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if align_data_blocks is not UNSET:
            field_dict["alignDataBlocks"] = align_data_blocks
        if decompress_before_storing is not UNSET:
            field_dict["decompressBeforeStoring"] = decompress_before_storing

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        align_data_blocks = d.pop("alignDataBlocks", UNSET)

        decompress_before_storing = d.pop("decompressBeforeStoring", UNSET)

        hpe_store_once_repository_advanced_settings_model = cls(
            align_data_blocks=align_data_blocks,
            decompress_before_storing=decompress_before_storing,
        )

        hpe_store_once_repository_advanced_settings_model.additional_properties = d
        return hpe_store_once_repository_advanced_settings_model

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
