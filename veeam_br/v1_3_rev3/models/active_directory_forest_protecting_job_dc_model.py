from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_inventory_platform_type import EInventoryPlatformType
from ..types import UNSET, Unset

T = TypeVar("T", bound="ActiveDirectoryForestProtectingJobDcModel")


@_attrs_define
class ActiveDirectoryForestProtectingJobDcModel:
    """Domain controller that a protecting job protects, that is, backs up in a way that meets the SLA requirements of the
    forest. Veeam Backup & Replication gets `fqdn`, `site` and `platform` from the current inventory each time you run
    the request.

        Attributes:
            dc_object_guid (UUID): Active Directory objectGUID of the domain controller.
            fqdn (str): Fully qualified domain name of the domain controller. If Veeam Backup & Replication cannot find the
                host record of the domain controller, the property contains an empty string.
            site (None | str | Unset): Active Directory site of the domain controller.
            platform (EInventoryPlatformType | Unset): Platform type of inventory object.
    """

    dc_object_guid: UUID
    fqdn: str
    site: None | str | Unset = UNSET
    platform: EInventoryPlatformType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dc_object_guid = str(self.dc_object_guid)

        fqdn = self.fqdn

        site: None | str | Unset
        if isinstance(self.site, Unset):
            site = UNSET
        else:
            site = self.site

        platform: str | Unset = UNSET
        if not isinstance(self.platform, Unset):
            platform = self.platform.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "dcObjectGuid": dc_object_guid,
                "fqdn": fqdn,
            }
        )
        if site is not UNSET:
            field_dict["site"] = site
        if platform is not UNSET:
            field_dict["platform"] = platform

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dc_object_guid = UUID(d.pop("dcObjectGuid"))

        fqdn = d.pop("fqdn")

        def _parse_site(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        site = _parse_site(d.pop("site", UNSET))

        _platform = d.pop("platform", UNSET)
        platform: EInventoryPlatformType | Unset
        if isinstance(_platform, Unset):
            platform = UNSET
        else:
            platform = EInventoryPlatformType(_platform)

        active_directory_forest_protecting_job_dc_model = cls(
            dc_object_guid=dc_object_guid,
            fqdn=fqdn,
            site=site,
            platform=platform,
        )

        active_directory_forest_protecting_job_dc_model.additional_properties = d
        return active_directory_forest_protecting_job_dc_model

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
