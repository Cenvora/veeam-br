from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_universal_cdp_destination_type import EUniversalCdpDestinationType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel
    from ..models.v_sphere_universal_cdp_destination_mapping_rule_model import (
        VSphereUniversalCdpDestinationMappingRuleModel,
    )


T = TypeVar("T", bound="VSphereUniversalCdpDestinationSettingsModel")


@_attrs_define
class VSphereUniversalCdpDestinationSettingsModel:
    """VMware vSphere destination for Universal CDP replicas: the target host or cluster, the default resource pool, VM
    folder and datastore, and mapping rules for individual replica VMs.

        Attributes:
            type_ (EUniversalCdpDestinationType): Type of a Universal CDP destination.
            host (InventoryObjectModel): Inventory object properties.
            resource_pool (InventoryObjectModel | Unset): Inventory object properties.
            folder (InventoryObjectModel | Unset): Inventory object properties.
            datastore (InventoryObjectModel | Unset): Inventory object properties.
            mapping_rules (list[VSphereUniversalCdpDestinationMappingRuleModel] | Unset): Mapping rules that define the
                location of files, disk provisioning types, resource pools and folders for individual replica VMs.
    """

    type_: EUniversalCdpDestinationType
    host: InventoryObjectModel
    resource_pool: InventoryObjectModel | Unset = UNSET
    folder: InventoryObjectModel | Unset = UNSET
    datastore: InventoryObjectModel | Unset = UNSET
    mapping_rules: list[VSphereUniversalCdpDestinationMappingRuleModel] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        host = self.host.to_dict()

        resource_pool: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resource_pool, Unset):
            resource_pool = self.resource_pool.to_dict()

        folder: dict[str, Any] | Unset = UNSET
        if not isinstance(self.folder, Unset):
            folder = self.folder.to_dict()

        datastore: dict[str, Any] | Unset = UNSET
        if not isinstance(self.datastore, Unset):
            datastore = self.datastore.to_dict()

        mapping_rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.mapping_rules, Unset):
            mapping_rules = []
            for mapping_rules_item_data in self.mapping_rules:
                mapping_rules_item = mapping_rules_item_data.to_dict()
                mapping_rules.append(mapping_rules_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "host": host,
            }
        )
        if resource_pool is not UNSET:
            field_dict["resourcePool"] = resource_pool
        if folder is not UNSET:
            field_dict["folder"] = folder
        if datastore is not UNSET:
            field_dict["datastore"] = datastore
        if mapping_rules is not UNSET:
            field_dict["mappingRules"] = mapping_rules

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inventory_object_model import InventoryObjectModel
        from ..models.v_sphere_universal_cdp_destination_mapping_rule_model import (
            VSphereUniversalCdpDestinationMappingRuleModel,
        )

        d = dict(src_dict)
        type_ = EUniversalCdpDestinationType(d.pop("type"))

        host = InventoryObjectModel.from_dict(d.pop("host"))

        _resource_pool = d.pop("resourcePool", UNSET)
        resource_pool: InventoryObjectModel | Unset
        if isinstance(_resource_pool, Unset):
            resource_pool = UNSET
        else:
            resource_pool = InventoryObjectModel.from_dict(_resource_pool)

        _folder = d.pop("folder", UNSET)
        folder: InventoryObjectModel | Unset
        if isinstance(_folder, Unset):
            folder = UNSET
        else:
            folder = InventoryObjectModel.from_dict(_folder)

        _datastore = d.pop("datastore", UNSET)
        datastore: InventoryObjectModel | Unset
        if isinstance(_datastore, Unset):
            datastore = UNSET
        else:
            datastore = InventoryObjectModel.from_dict(_datastore)

        _mapping_rules = d.pop("mappingRules", UNSET)
        mapping_rules: list[VSphereUniversalCdpDestinationMappingRuleModel] | Unset = (
            UNSET
        )
        if _mapping_rules is not UNSET:
            mapping_rules = []
            for mapping_rules_item_data in _mapping_rules:
                mapping_rules_item = (
                    VSphereUniversalCdpDestinationMappingRuleModel.from_dict(
                        mapping_rules_item_data
                    )
                )

                mapping_rules.append(mapping_rules_item)

        v_sphere_universal_cdp_destination_settings_model = cls(
            type_=type_,
            host=host,
            resource_pool=resource_pool,
            folder=folder,
            datastore=datastore,
            mapping_rules=mapping_rules,
        )

        v_sphere_universal_cdp_destination_settings_model.additional_properties = d
        return v_sphere_universal_cdp_destination_settings_model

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
