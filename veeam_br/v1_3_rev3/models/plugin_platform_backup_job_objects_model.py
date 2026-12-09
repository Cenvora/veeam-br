from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel


T = TypeVar("T", bound="PluginPlatformBackupJobObjectsModel")


@_attrs_define
class PluginPlatformBackupJobObjectsModel:
    """Objects included in and excluded from a Red Hat OpenStack or Virtuozzo backup job.

    Attributes:
        includes (list[InventoryObjectModel]): Array of objects processed by the job. To get the objects, run the [Get
            Inventory Objects](Inventory-Browser#operation/GetInventoryObjects) request. You can specify objects of the
            `OpenStack`, `Domain`, `Project`, `Region`, `Tag` and `VirtualMachine` types. All objects must belong to the
            platform of the job.
        excludes (list[InventoryObjectModel] | Unset): Array of objects excluded from the job. You can specify objects
            of the `OpenStack`, `Domain`, `Project`, `Region`, `Tag` and `VirtualMachine` types. All objects must belong to
            the platform of the job.
    """

    includes: list[InventoryObjectModel]
    excludes: list[InventoryObjectModel] | Unset = UNSET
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
        from ..models.inventory_object_model import InventoryObjectModel

        d = dict(src_dict)
        includes = []
        _includes = d.pop("includes")
        for includes_item_data in _includes:
            includes_item = InventoryObjectModel.from_dict(includes_item_data)

            includes.append(includes_item)

        _excludes = d.pop("excludes", UNSET)
        excludes: list[InventoryObjectModel] | Unset = UNSET
        if _excludes is not UNSET:
            excludes = []
            for excludes_item_data in _excludes:
                excludes_item = InventoryObjectModel.from_dict(excludes_item_data)

                excludes.append(excludes_item)

        plugin_platform_backup_job_objects_model = cls(
            includes=includes,
            excludes=excludes,
        )

        plugin_platform_backup_job_objects_model.additional_properties = d
        return plugin_platform_backup_job_objects_model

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
