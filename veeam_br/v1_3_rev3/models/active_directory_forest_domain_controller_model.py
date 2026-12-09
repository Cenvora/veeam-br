from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_active_directory_dc_mapping_type import EActiveDirectoryDcMappingType
from ..models.e_active_directory_forest_dc_compliance_status import (
    EActiveDirectoryForestDcComplianceStatus,
)
from ..models.e_inventory_platform_type import EInventoryPlatformType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.inventory_object_model import InventoryObjectModel


T = TypeVar("T", bound="ActiveDirectoryForestDomainControllerModel")


@_attrs_define
class ActiveDirectoryForestDomainControllerModel:
    """Domain controller added to the Active Directory forest and its machine mapping.<p>The `machine` property contains
    the inventory object to which the domain controller is mapped, in the format that the `machine` property of the
    mapping settings accepts. You can build the request body of the [Edit Microsoft Active Directory Forest](Inventory-
    Browser#operation/EditActiveDirectoryForest) request from this response without a new forest discovery. The response
    does not contain `machine` if the domain controller is not mapped or if Veeam Backup & Replication cannot find the
    mapped machine.</p><p>The `platform` and `path` properties are for display only. Veeam Backup & Replication
    calculates `platform` each time you get the forest. For VMware vSphere VMs, Veeam Backup & Replication updates
    `path` during each rescan of the forest. The response contains `platform` only if the domain controller is mapped to
    a machine, and `path` only for domain controllers backed up as VMs.</p><p>When you edit the forest, Veeam Backup &
    Replication reads only `dcObjectGuid`, `mapping` and `machine`&#58;<ul> <li>To unmap the domain controller, set
    `mapping` to `None`. Veeam Backup & Replication ignores `machine`.</li> <li>To map the domain controller to a
    machine, set `mapping` to `Auto` or `Manual` and specify `machine`.</li> <li>To change only the mapping type and
    keep the current machine, set `mapping` to `Auto` or `Manual` and omit `machine`. If the domain controller is not
    mapped, the request fails.</li></ul></p>

        Attributes:
            dc_object_guid (UUID): Active Directory objectGUID of the domain controller.
            fqdn (str): Fully qualified domain name of the domain controller. Veeam Backup & Replication ignores this value
                in the [Edit Microsoft Active Directory Forest](Inventory-Browser#operation/EditActiveDirectoryForest) request.
            mapping (EActiveDirectoryDcMappingType): Origin of the machine mapping of a domain controller. The mapping type
                defines how a rescan processes the mapping.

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
            site (None | str | Unset): Active Directory site of the domain controller. Veeam Backup & Replication ignores
                this value in the [Edit Microsoft Active Directory Forest](Inventory-
                Browser#operation/EditActiveDirectoryForest) request.
            machine (InventoryObjectModel | Unset): Inventory object properties.
            platform (EInventoryPlatformType | Unset): Platform type of inventory object.
            path (str | Unset): Inventory path of the mapped machine for domain controllers backed up as VMs, for example,
                `vcenter1/dcs/dc1`. For VMware vSphere VMs, the property contains the path as of the last rescan of the forest
                that resolved it. The response does not contain the property for physical and unmapped domain controllers.
    """

    dc_object_guid: UUID
    fqdn: str
    mapping: EActiveDirectoryDcMappingType
    status: EActiveDirectoryForestDcComplianceStatus
    site: None | str | Unset = UNSET
    machine: InventoryObjectModel | Unset = UNSET
    platform: EInventoryPlatformType | Unset = UNSET
    path: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dc_object_guid = str(self.dc_object_guid)

        fqdn = self.fqdn

        mapping = self.mapping.value

        status = self.status.value

        site: None | str | Unset
        if isinstance(self.site, Unset):
            site = UNSET
        else:
            site = self.site

        machine: dict[str, Any] | Unset = UNSET
        if not isinstance(self.machine, Unset):
            machine = self.machine.to_dict()

        platform: str | Unset = UNSET
        if not isinstance(self.platform, Unset):
            platform = self.platform.value

        path = self.path

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "dcObjectGuid": dc_object_guid,
                "fqdn": fqdn,
                "mapping": mapping,
                "status": status,
            }
        )
        if site is not UNSET:
            field_dict["site"] = site
        if machine is not UNSET:
            field_dict["machine"] = machine
        if platform is not UNSET:
            field_dict["platform"] = platform
        if path is not UNSET:
            field_dict["path"] = path

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.inventory_object_model import InventoryObjectModel

        d = dict(src_dict)
        dc_object_guid = UUID(d.pop("dcObjectGuid"))

        fqdn = d.pop("fqdn")

        mapping = EActiveDirectoryDcMappingType(d.pop("mapping"))

        status = EActiveDirectoryForestDcComplianceStatus(d.pop("status"))

        def _parse_site(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        site = _parse_site(d.pop("site", UNSET))

        _machine = d.pop("machine", UNSET)
        machine: InventoryObjectModel | Unset
        if isinstance(_machine, Unset):
            machine = UNSET
        else:
            machine = InventoryObjectModel.from_dict(_machine)

        _platform = d.pop("platform", UNSET)
        platform: EInventoryPlatformType | Unset
        if isinstance(_platform, Unset):
            platform = UNSET
        else:
            platform = EInventoryPlatformType(_platform)

        path = d.pop("path", UNSET)

        active_directory_forest_domain_controller_model = cls(
            dc_object_guid=dc_object_guid,
            fqdn=fqdn,
            mapping=mapping,
            status=status,
            site=site,
            machine=machine,
            platform=platform,
            path=path,
        )

        active_directory_forest_domain_controller_model.additional_properties = d
        return active_directory_forest_domain_controller_model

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
