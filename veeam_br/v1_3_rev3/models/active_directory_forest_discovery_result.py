from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.active_directory_forest_discovered_dc_model import (
        ActiveDirectoryForestDiscoveredDcModel,
    )


T = TypeVar("T", bound="ActiveDirectoryForestDiscoveryResult")


@_attrs_define
class ActiveDirectoryForestDiscoveryResult:
    """Details on the discovered Active Directory forest, including the forest identity and the domain controllers with
    suggested machine mappings. Discovery does not add the forest. To add the forest, run the [Add Microsoft Active
    Directory Forest](Inventory-Browser#operation/CreateActiveDirectoryForest) request with `rootDomainFqdn`,
    `rootDomainAdId` and `domainControllers` from the result, and the ID of the credentials record in `credentialsId`.
    You can edit the suggested mappings in `domainControllers` before you add the forest.

        Attributes:
            root_domain_fqdn (str): Fully qualified domain name of the forest root domain.
            root_domain_ad_id (UUID): Active Directory objectGUID of the crossRef object of the forest root domain. When you
                add the forest, Veeam Backup & Replication uses the objectGUID to identify the forest.
            domain_controllers (list[ActiveDirectoryForestDiscoveredDcModel]): Array of domain controllers discovered in the
                forest, each with a suggested machine mapping. The response does not contain read-only domain controllers
                (RODCs).
    """

    root_domain_fqdn: str
    root_domain_ad_id: UUID
    domain_controllers: list[ActiveDirectoryForestDiscoveredDcModel]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        root_domain_fqdn = self.root_domain_fqdn

        root_domain_ad_id = str(self.root_domain_ad_id)

        domain_controllers = []
        for domain_controllers_item_data in self.domain_controllers:
            domain_controllers_item = domain_controllers_item_data.to_dict()
            domain_controllers.append(domain_controllers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rootDomainFqdn": root_domain_fqdn,
                "rootDomainAdId": root_domain_ad_id,
                "domainControllers": domain_controllers,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_directory_forest_discovered_dc_model import (
            ActiveDirectoryForestDiscoveredDcModel,
        )

        d = dict(src_dict)
        root_domain_fqdn = d.pop("rootDomainFqdn")

        root_domain_ad_id = UUID(d.pop("rootDomainAdId"))

        domain_controllers = []
        _domain_controllers = d.pop("domainControllers")
        for domain_controllers_item_data in _domain_controllers:
            domain_controllers_item = ActiveDirectoryForestDiscoveredDcModel.from_dict(
                domain_controllers_item_data
            )

            domain_controllers.append(domain_controllers_item)

        active_directory_forest_discovery_result = cls(
            root_domain_fqdn=root_domain_fqdn,
            root_domain_ad_id=root_domain_ad_id,
            domain_controllers=domain_controllers,
        )

        active_directory_forest_discovery_result.additional_properties = d
        return active_directory_forest_discovery_result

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
