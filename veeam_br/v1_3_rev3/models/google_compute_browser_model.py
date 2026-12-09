from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_cloud_service_type import ECloudServiceType

if TYPE_CHECKING:
    from ..models.google_compute_region_browser_model import (
        GoogleComputeRegionBrowserModel,
    )


T = TypeVar("T", bound="GoogleComputeBrowserModel")


@_attrs_define
class GoogleComputeBrowserModel:
    """Google Compute Engine account.

    Attributes:
        credentials_id (UUID): ID of the cloud credentials record.
        service_type (ECloudServiceType): Type of cloud service.
        regions (list[GoogleComputeRegionBrowserModel]): Array of regions.
    """

    credentials_id: UUID
    service_type: ECloudServiceType
    regions: list[GoogleComputeRegionBrowserModel]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        credentials_id = str(self.credentials_id)

        service_type = self.service_type.value

        regions = []
        for regions_item_data in self.regions:
            regions_item = regions_item_data.to_dict()
            regions.append(regions_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "credentialsId": credentials_id,
                "serviceType": service_type,
                "regions": regions,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.google_compute_region_browser_model import (
            GoogleComputeRegionBrowserModel,
        )

        d = dict(src_dict)
        credentials_id = UUID(d.pop("credentialsId"))

        service_type = ECloudServiceType(d.pop("serviceType"))

        regions = []
        _regions = d.pop("regions")
        for regions_item_data in _regions:
            regions_item = GoogleComputeRegionBrowserModel.from_dict(regions_item_data)

            regions.append(regions_item)

        google_compute_browser_model = cls(
            credentials_id=credentials_id,
            service_type=service_type,
            regions=regions,
        )

        google_compute_browser_model.additional_properties = d
        return google_compute_browser_model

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
