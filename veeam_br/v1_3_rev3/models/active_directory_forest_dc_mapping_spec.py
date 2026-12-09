from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.active_directory_dc_mapping_spec import ActiveDirectoryDcMappingSpec


T = TypeVar("T", bound="ActiveDirectoryForestDcMappingSpec")


@_attrs_define
class ActiveDirectoryForestDcMappingSpec:
    """Domain controller and its machine mapping. The format is the same as the format of the `domainControllers` items
    returned by forest discovery, so you can specify these items without changes.<p>The [Add Microsoft Active Directory
    Forest](Inventory-Browser#operation/CreateActiveDirectoryForest) and [Discover Microsoft Active Directory Forest
    Backup Jobs](Inventory-Browser#operation/DiscoverActiveDirectoryForestProtectingJobs) requests use this model. If an
    item has no `mapping`, the forest is added with the domain controller unmapped, and backup job discovery skips the
    domain controller. These requests do not connect to Active Directory, so specify the full identity of the domain
    controller, not only the objectGUID.</p><p>When you add the forest and the topology of the last forest discovery is
    still cached, Veeam Backup & Replication checks the specified identity against this topology. The domain controller
    must belong to the topology, and `fqdn` must match the topology. If you specify `site` and `biosUuid`, Veeam Backup
    & Replication checks these values too. A mapping of the `Auto` type is accepted only if its machine is the machine
    that discovery suggested for the domain controller. For a mapping of the `Manual` type, Veeam Backup & Replication
    checks only that the machine exists in the inventory. A mapping without `type` is treated as `Manual`.</p>

        Attributes:
            dc_object_guid (UUID): Active Directory objectGUID of the domain controller, as returned by forest discovery.
            fqdn (str): Fully qualified domain name of the domain controller, as returned by forest discovery.
            domain_name (str): Fully qualified DNS name of the Active Directory domain to which the domain controller
                belongs, as returned by forest discovery. Specify the value without changes. Veeam Backup & Replication uses the
                name to identify the domain. If discovery cannot determine the domain of a domain controller, the discovery
                fails, so the discovery result always contains this value.
            site (None | str | Unset): Active Directory site of the domain controller, as returned by forest discovery. When
                you add the forest, Veeam Backup & Replication saves the site with the domain controller.
            bios_uuid (None | Unset | UUID): SMBIOS UUID of the machine of the domain controller, as returned by forest
                discovery. When you add the forest, Veeam Backup & Replication uses the UUID to find an existing infrastructure
                record for the same machine, for example, a managed server, and reuses the record instead of creating a
                duplicate.
            mapping (ActiveDirectoryDcMappingSpec | Unset): Machine mapping of a domain controller. The `machine` property
                specifies an existing inventory object&#58; a VMware vSphere VM, a Microsoft Hyper-V VM or a machine with Veeam
                Agent added to the inventory (`platform` set to `Agent`). The `type` property defines who specified the mapping
                and whether a rescan can change the mapping. Forest discovery returns the property with a value. If you omit the
                property, Veeam Backup & Replication uses `Manual`. To let a rescan re-evaluate an `Auto` mapping, specify
                `type` explicitly.
    """

    dc_object_guid: UUID
    fqdn: str
    domain_name: str
    site: None | str | Unset = UNSET
    bios_uuid: None | Unset | UUID = UNSET
    mapping: ActiveDirectoryDcMappingSpec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dc_object_guid = str(self.dc_object_guid)

        fqdn = self.fqdn

        domain_name = self.domain_name

        site: None | str | Unset
        if isinstance(self.site, Unset):
            site = UNSET
        else:
            site = self.site

        bios_uuid: None | str | Unset
        if isinstance(self.bios_uuid, Unset):
            bios_uuid = UNSET
        elif isinstance(self.bios_uuid, UUID):
            bios_uuid = str(self.bios_uuid)
        else:
            bios_uuid = self.bios_uuid

        mapping: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mapping, Unset):
            mapping = self.mapping.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "dcObjectGuid": dc_object_guid,
                "fqdn": fqdn,
                "domainName": domain_name,
            }
        )
        if site is not UNSET:
            field_dict["site"] = site
        if bios_uuid is not UNSET:
            field_dict["biosUuid"] = bios_uuid
        if mapping is not UNSET:
            field_dict["mapping"] = mapping

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.active_directory_dc_mapping_spec import (
            ActiveDirectoryDcMappingSpec,
        )

        d = dict(src_dict)
        dc_object_guid = UUID(d.pop("dcObjectGuid"))

        fqdn = d.pop("fqdn")

        domain_name = d.pop("domainName")

        def _parse_site(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        site = _parse_site(d.pop("site", UNSET))

        def _parse_bios_uuid(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bios_uuid_type_0 = UUID(data)

                return bios_uuid_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        bios_uuid = _parse_bios_uuid(d.pop("biosUuid", UNSET))

        _mapping = d.pop("mapping", UNSET)
        mapping: ActiveDirectoryDcMappingSpec | Unset
        if isinstance(_mapping, Unset):
            mapping = UNSET
        else:
            mapping = ActiveDirectoryDcMappingSpec.from_dict(_mapping)

        active_directory_forest_dc_mapping_spec = cls(
            dc_object_guid=dc_object_guid,
            fqdn=fqdn,
            domain_name=domain_name,
            site=site,
            bios_uuid=bios_uuid,
            mapping=mapping,
        )

        active_directory_forest_dc_mapping_spec.additional_properties = d
        return active_directory_forest_dc_mapping_spec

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
