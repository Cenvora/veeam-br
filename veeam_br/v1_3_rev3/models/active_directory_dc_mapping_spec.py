from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_active_directory_dc_mapping_type import EActiveDirectoryDcMappingType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel


T = TypeVar("T", bound="ActiveDirectoryDcMappingSpec")


@_attrs_define
class ActiveDirectoryDcMappingSpec:
    """Machine mapping of a domain controller. The `machine` property specifies an existing inventory object&#58; a VMware
    vSphere VM, a Microsoft Hyper-V VM or a machine with Veeam Agent added to the inventory (`platform` set to `Agent`).
    The `type` property defines who specified the mapping and whether a rescan can change the mapping. Forest discovery
    returns the property with a value. If you omit the property, Veeam Backup & Replication uses `Manual`. To let a
    rescan re-evaluate an `Auto` mapping, specify `type` explicitly.

        Attributes:
            machine (InventoryObjectModel): Inventory object properties.
            type_ (EActiveDirectoryDcMappingType | Unset): Origin of the machine mapping of a domain controller. The mapping
                type defines how a rescan processes the mapping.

                | Enum Value | Description |
                |---|---|
                | Auto | Veeam Backup & Replication mapped the machine automatically. In a discovery result, `mapping` contains
                the suggested machine. A rescan re-evaluates the mapping and can change it. |
                | Manual | The user mapped the machine. In a discovery result, this type means that Veeam Backup & Replication
                did not find an unambiguous match. A rescan does not change the mapping. |
                | None | The domain controller is not mapped. A rescan tries to find a matching machine. |

                You cannot specify `None` as the `type` of the mapping settings. To add a domain controller without a mapping or
                to skip it in backup job discovery, omit `mapping`. To unmap a domain controller when you edit the forest, set
                `mapping` of the domain controller to `None`.
    """

    machine: InventoryObjectModel
    type_: EActiveDirectoryDcMappingType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        machine = self.machine.to_dict()

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "machine": machine,
            }
        )
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.inventory_object_model import InventoryObjectModel

        d = dict(src_dict)
        machine = InventoryObjectModel.from_dict(d.pop("machine"))

        _type_ = d.pop("type", UNSET)
        type_: EActiveDirectoryDcMappingType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = EActiveDirectoryDcMappingType(_type_)

        active_directory_dc_mapping_spec = cls(
            machine=machine,
            type_=type_,
        )

        active_directory_dc_mapping_spec.additional_properties = d
        return active_directory_dc_mapping_spec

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
