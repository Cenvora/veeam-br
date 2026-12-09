from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_active_directory_dc_mapping_type import EActiveDirectoryDcMappingType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.active_directory_dc_mapping_spec import ActiveDirectoryDcMappingSpec


T = TypeVar("T", bound="ActiveDirectoryForestDiscoveredDcModel")


@_attrs_define
class ActiveDirectoryForestDiscoveredDcModel:
    """Discovered domain controller and the suggested machine mapping. The model has the same format as the
    `domainControllers` items of the [Discover Microsoft Active Directory Forest Backup Jobs](Inventory-
    Browser#operation/DiscoverActiveDirectoryForestProtectingJobs) and [Add Microsoft Active Directory
    Forest](Inventory-Browser#operation/CreateActiveDirectoryForest) requests, so you can specify the item in these
    requests without changes or with an edited `mapping`. These requests use the mapping type from `mapping.type`. The
    `mappingType` property contains the same value at the domain controller level.

        Attributes:
            dc_object_guid (UUID): Active Directory objectGUID of the domain controller. The objectGUID does not change if
                the domain controller is renamed, so Veeam Backup & Replication uses it to apply the discovered mapping when you
                add the forest.
            fqdn (str): Fully qualified domain name of the domain controller.
            domain_name (str): DNS name of the Active Directory domain to which the domain controller belongs. Veeam Backup
                & Replication uses the name to identify the domain and to group domain controllers by domain. If discovery
                cannot determine the domain of a domain controller, the discovery fails, so the property always has a value.
            mapping_type (EActiveDirectoryDcMappingType): Origin of the machine mapping of a domain controller. The mapping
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
            site (None | str | Unset): Active Directory site to which the server object of the domain controller belongs. If
                Veeam Backup & Replication cannot determine the site, the property is empty.
            bios_uuid (None | Unset | UUID): SMBIOS UUID of the machine of the domain controller. If Veeam Backup &
                Replication cannot get the UUID during discovery, for example, because of insufficient permissions or because
                the machine is unavailable, the property is `null`.
            mapping (ActiveDirectoryDcMappingSpec | Unset): Machine mapping of a domain controller. The `machine` property
                specifies an existing inventory object&#58; a VMware vSphere VM, a Microsoft Hyper-V VM or a machine with Veeam
                Agent added to the inventory (`platform` set to `Agent`). The `type` property defines who specified the mapping
                and whether a rescan can change the mapping. Forest discovery returns the property with a value. If you omit the
                property, Veeam Backup & Replication uses `Manual`. To let a rescan re-evaluate an `Auto` mapping, specify
                `type` explicitly.
            machine_object_id (None | Unset | UUID): ID of the backup object that represents the machine suggested in
                `mapping`. The property is `null` if no backup job or restore point includes the machine yet, or if Veeam Backup
                & Replication does not suggest a mapping for the domain controller. Do not confuse this property with
                `mapping.machine.objectId`, which contains the object reference on the virtualization platform.
    """

    dc_object_guid: UUID
    fqdn: str
    domain_name: str
    mapping_type: EActiveDirectoryDcMappingType
    site: None | str | Unset = UNSET
    bios_uuid: None | Unset | UUID = UNSET
    mapping: ActiveDirectoryDcMappingSpec | Unset = UNSET
    machine_object_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dc_object_guid = str(self.dc_object_guid)

        fqdn = self.fqdn

        domain_name = self.domain_name

        mapping_type = self.mapping_type.value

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

        machine_object_id: None | str | Unset
        if isinstance(self.machine_object_id, Unset):
            machine_object_id = UNSET
        elif isinstance(self.machine_object_id, UUID):
            machine_object_id = str(self.machine_object_id)
        else:
            machine_object_id = self.machine_object_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "dcObjectGuid": dc_object_guid,
                "fqdn": fqdn,
                "domainName": domain_name,
                "mappingType": mapping_type,
            }
        )
        if site is not UNSET:
            field_dict["site"] = site
        if bios_uuid is not UNSET:
            field_dict["biosUuid"] = bios_uuid
        if mapping is not UNSET:
            field_dict["mapping"] = mapping
        if machine_object_id is not UNSET:
            field_dict["machineObjectId"] = machine_object_id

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

        mapping_type = EActiveDirectoryDcMappingType(d.pop("mappingType"))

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

        def _parse_machine_object_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                machine_object_id_type_0 = UUID(data)

                return machine_object_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        machine_object_id = _parse_machine_object_id(d.pop("machineObjectId", UNSET))

        active_directory_forest_discovered_dc_model = cls(
            dc_object_guid=dc_object_guid,
            fqdn=fqdn,
            domain_name=domain_name,
            mapping_type=mapping_type,
            site=site,
            bios_uuid=bios_uuid,
            mapping=mapping,
            machine_object_id=machine_object_id,
        )

        active_directory_forest_discovered_dc_model.additional_properties = d
        return active_directory_forest_discovered_dc_model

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
