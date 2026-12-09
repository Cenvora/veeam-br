from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_active_directory_forest_domain_compliance_status import (
    EActiveDirectoryForestDomainComplianceStatus,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.active_directory_forest_state_domain_controller_model import (
        ActiveDirectoryForestStateDomainControllerModel,
    )


T = TypeVar("T", bound="ActiveDirectoryForestStateDomainModel")


@_attrs_define
class ActiveDirectoryForestStateDomainModel:
    """Active Directory domain in the state of a forest. Child domains are listed in `childDomains`, and the `domains`
    array of the forest contains only the root domains. To get the domain settings and mapping details, run the [Get
    Microsoft Active Directory Forest](Inventory-Browser#operation/GetActiveDirectoryForest) request.

        Attributes:
            dns_root (str): DNS name of the domain, for example, `corp.example.com`. The name identifies the domain in the
                forest.
            status (EActiveDirectoryForestDomainComplianceStatus): Protection status of the Active Directory domain, as
                calculated by the last SLA compliance check.

                | Enum Value | Description |
                |---|---|
                | NotEvaluated | The last session did not check the domain because the automatic rescan schedule of the forest
                is disabled, the domain is excluded from SLA compliance checks, no rescan has run yet or the SLA compliance
                check could not complete. |
                | Protected | The domain meets the SLA requirements. If `slaRequirements.requireAllDomainControllers` is `true`,
                all domain controllers of the domain are protected. Otherwise, at least one domain controller of the domain is
                protected. |
                | Unprotected | The domain does not meet the SLA requirements. |
            child_domains (list[ActiveDirectoryForestStateDomainModel]): Array of domains directly under this domain in the
                domain tree of the forest. For a domain without child domains, the array is empty. The `domains` array of the
                forest contains only the root domains of the tree. The nesting follows the Active Directory naming context. If a
                topology rescan has not processed a domain yet, Veeam Backup & Replication places the domain in the tree by the
                suffix of its DNS name.
            domain_controllers (list[ActiveDirectoryForestStateDomainControllerModel] | Unset): Array of domain controllers
                of the domain, each with its FQDN and protection status. The response does not contain read-only domain
                controllers (RODCs).
    """

    dns_root: str
    status: EActiveDirectoryForestDomainComplianceStatus
    child_domains: list[ActiveDirectoryForestStateDomainModel]
    domain_controllers: (
        list[ActiveDirectoryForestStateDomainControllerModel] | Unset
    ) = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dns_root = self.dns_root

        status = self.status.value

        child_domains = []
        for child_domains_item_data in self.child_domains:
            child_domains_item = child_domains_item_data.to_dict()
            child_domains.append(child_domains_item)

        domain_controllers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.domain_controllers, Unset):
            domain_controllers = []
            for domain_controllers_item_data in self.domain_controllers:
                domain_controllers_item = domain_controllers_item_data.to_dict()
                domain_controllers.append(domain_controllers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "dnsRoot": dns_root,
                "status": status,
                "childDomains": child_domains,
            }
        )
        if domain_controllers is not UNSET:
            field_dict["domainControllers"] = domain_controllers

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_directory_forest_state_domain_controller_model import (
            ActiveDirectoryForestStateDomainControllerModel,
        )

        d = dict(src_dict)
        dns_root = d.pop("dnsRoot")

        status = EActiveDirectoryForestDomainComplianceStatus(d.pop("status"))

        child_domains = []
        _child_domains = d.pop("childDomains")
        for child_domains_item_data in _child_domains:
            child_domains_item = ActiveDirectoryForestStateDomainModel.from_dict(
                child_domains_item_data
            )

            child_domains.append(child_domains_item)

        _domain_controllers = d.pop("domainControllers", UNSET)
        domain_controllers: (
            list[ActiveDirectoryForestStateDomainControllerModel] | Unset
        ) = UNSET
        if _domain_controllers is not UNSET:
            domain_controllers = []
            for domain_controllers_item_data in _domain_controllers:
                domain_controllers_item = (
                    ActiveDirectoryForestStateDomainControllerModel.from_dict(
                        domain_controllers_item_data
                    )
                )

                domain_controllers.append(domain_controllers_item)

        active_directory_forest_state_domain_model = cls(
            dns_root=dns_root,
            status=status,
            child_domains=child_domains,
            domain_controllers=domain_controllers,
        )

        active_directory_forest_state_domain_model.additional_properties = d
        return active_directory_forest_state_domain_model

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
