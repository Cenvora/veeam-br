from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_active_directory_forest_domain_compliance_status import (
    EActiveDirectoryForestDomainComplianceStatus,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.active_directory_forest_domain_controller_model import (
        ActiveDirectoryForestDomainControllerModel,
    )


T = TypeVar("T", bound="ActiveDirectoryForestDomainModel")


@_attrs_define
class ActiveDirectoryForestDomainModel:
    """Active Directory domain of the forest. The model contains the domain controllers of the domain, its child domains
    and its SLA compliance status. The `status` property contains the status that the last session of the SLA Compliance
    job set for the domain. The `domainControllers` property contains all domain controllers of the domain and their
    machine mappings. The `childDomains` property contains the domains directly under this domain and forms the domain
    tree of the forest.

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
            domain_controllers (list[ActiveDirectoryForestDomainControllerModel]): Array of domain controllers of the domain
                and their machine mappings. The response does not contain read-only domain controllers (RODCs).
            child_domains (list[ActiveDirectoryForestDomainModel]): Array of domains directly under this domain in the
                domain tree of the forest. For a domain without child domains, the array is empty. The `domains` array of the
                forest contains only the root domains of the tree. The nesting follows the Active Directory naming context. If a
                topology rescan has not processed a domain yet, Veeam Backup & Replication places the domain in the tree by the
                suffix of its DNS name.
            domain_ad_id (None | Unset | UUID): Active Directory objectGUID of the domain, that is, of the head object of
                the domain naming context. Veeam Backup & Replication reads the objectGUID from the global catalog during a
                topology rescan. The property is `null` if no rescan has read the objectGUID yet, for example, for a domain that
                was specified only when you added or edited the forest.
    """

    dns_root: str
    status: EActiveDirectoryForestDomainComplianceStatus
    domain_controllers: list[ActiveDirectoryForestDomainControllerModel]
    child_domains: list[ActiveDirectoryForestDomainModel]
    domain_ad_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dns_root = self.dns_root

        status = self.status.value

        domain_controllers = []
        for domain_controllers_item_data in self.domain_controllers:
            domain_controllers_item = domain_controllers_item_data.to_dict()
            domain_controllers.append(domain_controllers_item)

        child_domains = []
        for child_domains_item_data in self.child_domains:
            child_domains_item = child_domains_item_data.to_dict()
            child_domains.append(child_domains_item)

        domain_ad_id: None | str | Unset
        if isinstance(self.domain_ad_id, Unset):
            domain_ad_id = UNSET
        elif isinstance(self.domain_ad_id, UUID):
            domain_ad_id = str(self.domain_ad_id)
        else:
            domain_ad_id = self.domain_ad_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "dnsRoot": dns_root,
                "status": status,
                "domainControllers": domain_controllers,
                "childDomains": child_domains,
            }
        )
        if domain_ad_id is not UNSET:
            field_dict["domainAdId"] = domain_ad_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_directory_forest_domain_controller_model import (
            ActiveDirectoryForestDomainControllerModel,
        )

        d = dict(src_dict)
        dns_root = d.pop("dnsRoot")

        status = EActiveDirectoryForestDomainComplianceStatus(d.pop("status"))

        domain_controllers = []
        _domain_controllers = d.pop("domainControllers")
        for domain_controllers_item_data in _domain_controllers:
            domain_controllers_item = (
                ActiveDirectoryForestDomainControllerModel.from_dict(
                    domain_controllers_item_data
                )
            )

            domain_controllers.append(domain_controllers_item)

        child_domains = []
        _child_domains = d.pop("childDomains")
        for child_domains_item_data in _child_domains:
            child_domains_item = ActiveDirectoryForestDomainModel.from_dict(
                child_domains_item_data
            )

            child_domains.append(child_domains_item)

        def _parse_domain_ad_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                domain_ad_id_type_0 = UUID(data)

                return domain_ad_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        domain_ad_id = _parse_domain_ad_id(d.pop("domainAdId", UNSET))

        active_directory_forest_domain_model = cls(
            dns_root=dns_root,
            status=status,
            domain_controllers=domain_controllers,
            child_domains=child_domains,
            domain_ad_id=domain_ad_id,
        )

        active_directory_forest_domain_model.additional_properties = d
        return active_directory_forest_domain_model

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
