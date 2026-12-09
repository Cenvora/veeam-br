from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.active_directory_forest_dc_mapping_spec import (
        ActiveDirectoryForestDcMappingSpec,
    )


T = TypeVar("T", bound="ActiveDirectoryProtectingJobsDiscoverySpec")


@_attrs_define
class ActiveDirectoryProtectingJobsDiscoverySpec:
    """Settings for discovery of backup jobs that already include the specified domain controllers. Specify the
    `domainControllers` array from the forest discovery result. Veeam Backup & Replication skips domain controllers
    without `mapping`. The request does not save any data.

        Attributes:
            domain_controllers (list[ActiveDirectoryForestDcMappingSpec]): Array of domain controllers to check, in the
                format that forest discovery returns and the [Add Microsoft Active Directory Forest](Inventory-
                Browser#operation/CreateActiveDirectoryForest) request accepts.
    """

    domain_controllers: list[ActiveDirectoryForestDcMappingSpec]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        domain_controllers = []
        for domain_controllers_item_data in self.domain_controllers:
            domain_controllers_item = domain_controllers_item_data.to_dict()
            domain_controllers.append(domain_controllers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "domainControllers": domain_controllers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_directory_forest_dc_mapping_spec import (
            ActiveDirectoryForestDcMappingSpec,
        )

        d = dict(src_dict)
        domain_controllers = []
        _domain_controllers = d.pop("domainControllers")
        for domain_controllers_item_data in _domain_controllers:
            domain_controllers_item = ActiveDirectoryForestDcMappingSpec.from_dict(
                domain_controllers_item_data
            )

            domain_controllers.append(domain_controllers_item)

        active_directory_protecting_jobs_discovery_spec = cls(
            domain_controllers=domain_controllers,
        )

        active_directory_protecting_jobs_discovery_spec.additional_properties = d
        return active_directory_protecting_jobs_discovery_spec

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
