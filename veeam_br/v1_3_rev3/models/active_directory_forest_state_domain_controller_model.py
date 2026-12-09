from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_active_directory_forest_dc_compliance_status import (
    EActiveDirectoryForestDcComplianceStatus,
)

T = TypeVar("T", bound="ActiveDirectoryForestStateDomainControllerModel")


@_attrs_define
class ActiveDirectoryForestStateDomainControllerModel:
    """Domain controller in the state of an Active Directory forest. To get the mapping and protection details, run the
    [Get Microsoft Active Directory Forest](Inventory-Browser#operation/GetActiveDirectoryForest) request.

        Attributes:
            fqdn (str): Fully qualified domain name of the domain controller.
            status (EActiveDirectoryForestDcComplianceStatus): Protection status of the domain controller, as calculated by
                the last SLA compliance check.

                | Enum Value | Description |
                |---|---|
                | Protected | A backup job backs up the domain controller in a way that meets the SLA requirements of the
                forest. |
                | Unprotected | No backup job backs up the domain controller in a way that meets the SLA requirements. |
                | NotEvaluated | The last session did not check the domain controller because its domain is excluded from SLA
                compliance checks, the automatic rescan schedule of the forest is disabled or the SLA compliance check could not
                run. |
    """

    fqdn: str
    status: EActiveDirectoryForestDcComplianceStatus
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fqdn = self.fqdn

        status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fqdn": fqdn,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        fqdn = d.pop("fqdn")

        status = EActiveDirectoryForestDcComplianceStatus(d.pop("status"))

        active_directory_forest_state_domain_controller_model = cls(
            fqdn=fqdn,
            status=status,
        )

        active_directory_forest_state_domain_controller_model.additional_properties = d
        return active_directory_forest_state_domain_controller_model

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
