from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_compression_level import ECompressionLevel
from ..models.e_storage_optimization import EStorageOptimization
from ..types import UNSET, Unset

T = TypeVar("T", bound="PluginPlatformBackupJobAdvancedSettingsModel")


@_attrs_define
class PluginPlatformBackupJobAdvancedSettingsModel:
    """Advanced settings for a Red Hat OpenStack or Virtuozzo backup job.

    Attributes:
        compression (ECompressionLevel | Unset): Compression level.
        block_size (EStorageOptimization | Unset): Storage optimization (depends on the target storage type and the size
            of your files).
    """

    compression: ECompressionLevel | Unset = UNSET
    block_size: EStorageOptimization | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        compression: str | Unset = UNSET
        if not isinstance(self.compression, Unset):
            compression = self.compression.value

        block_size: str | Unset = UNSET
        if not isinstance(self.block_size, Unset):
            block_size = self.block_size.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if compression is not UNSET:
            field_dict["compression"] = compression
        if block_size is not UNSET:
            field_dict["blockSize"] = block_size

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _compression = d.pop("compression", UNSET)
        compression: ECompressionLevel | Unset
        if isinstance(_compression, Unset):
            compression = UNSET
        else:
            compression = ECompressionLevel(_compression)

        _block_size = d.pop("blockSize", UNSET)
        block_size: EStorageOptimization | Unset
        if isinstance(_block_size, Unset):
            block_size = UNSET
        else:
            block_size = EStorageOptimization(_block_size)

        plugin_platform_backup_job_advanced_settings_model = cls(
            compression=compression,
            block_size=block_size,
        )

        plugin_platform_backup_job_advanced_settings_model.additional_properties = d
        return plugin_platform_backup_job_advanced_settings_model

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
