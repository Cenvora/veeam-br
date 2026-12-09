from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AzureComputeBrowserFilters")


@_attrs_define
class AzureComputeBrowserFilters:
    """Microsoft Azure compute hierarchy filters. Using the filters reduces not only the number of records in the response
    body but also the response time. To get the fastest response, specify both `subscriptionId` and `location`. If you
    omit both, the request takes the longest time.

        Attributes:
            show_all_storage_accounts (bool | Unset): This property is deprecated. For the `AzureCompute` service type,
                Veeam Backup & Replication ignores the property: the browse operation uses Microsoft Azure Compute credentials,
                which are not associated with a single storage account, so the response always contains all storage accounts
                available in the location. Default: False.
            subscription_id (str | Unset): Filters compute resources by ID that Veeam Backup & Replication assigned to the
                Microsoft Azure subscription. To get the ID, run the [Get All Cloud
                Credentials](Credentials#operation/GetAllCloudCreds) request.
            location (str | Unset): Filters compute resources by Microsoft Azure location name.
            has_networks (bool | Unset): If `true`, the result contains Microsoft Azure resource groups with virtual
                networks only. Default: False.
            show_all_instance_sizes (bool | Unset): If `true`, the result contains all records of instanceSizes available
                for the given subscription and location. Default: False.
            show_storage_accounts (bool | Unset): If `false`, the response does not contain Microsoft Azure storage accounts
                and VM sizes (`instanceSizes`), and the response contains all locations available to the subscription, not only
                the locations that contain a storage account. In this case, Veeam Backup & Replication does not retrieve VM
                sizes and resource SKUs, which takes most of the response time. To get a list of locations the fastest way, set
                this property to `false`. Default: True.
            show_resource_groups (bool | Unset): If `false`, the response does not contain Microsoft Azure resource groups
                and the virtual networks, subnets and network security groups nested in them. Default: True.
    """

    show_all_storage_accounts: bool | Unset = False
    subscription_id: str | Unset = UNSET
    location: str | Unset = UNSET
    has_networks: bool | Unset = False
    show_all_instance_sizes: bool | Unset = False
    show_storage_accounts: bool | Unset = True
    show_resource_groups: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        show_all_storage_accounts = self.show_all_storage_accounts

        subscription_id = self.subscription_id

        location = self.location

        has_networks = self.has_networks

        show_all_instance_sizes = self.show_all_instance_sizes

        show_storage_accounts = self.show_storage_accounts

        show_resource_groups = self.show_resource_groups

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if show_all_storage_accounts is not UNSET:
            field_dict["showAllStorageAccounts"] = show_all_storage_accounts
        if subscription_id is not UNSET:
            field_dict["subscriptionId"] = subscription_id
        if location is not UNSET:
            field_dict["location"] = location
        if has_networks is not UNSET:
            field_dict["hasNetworks"] = has_networks
        if show_all_instance_sizes is not UNSET:
            field_dict["showAllInstanceSizes"] = show_all_instance_sizes
        if show_storage_accounts is not UNSET:
            field_dict["showStorageAccounts"] = show_storage_accounts
        if show_resource_groups is not UNSET:
            field_dict["showResourceGroups"] = show_resource_groups

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        show_all_storage_accounts = d.pop("showAllStorageAccounts", UNSET)

        subscription_id = d.pop("subscriptionId", UNSET)

        location = d.pop("location", UNSET)

        has_networks = d.pop("hasNetworks", UNSET)

        show_all_instance_sizes = d.pop("showAllInstanceSizes", UNSET)

        show_storage_accounts = d.pop("showStorageAccounts", UNSET)

        show_resource_groups = d.pop("showResourceGroups", UNSET)

        azure_compute_browser_filters = cls(
            show_all_storage_accounts=show_all_storage_accounts,
            subscription_id=subscription_id,
            location=location,
            has_networks=has_networks,
            show_all_instance_sizes=show_all_instance_sizes,
            show_storage_accounts=show_storage_accounts,
            show_resource_groups=show_resource_groups,
        )

        azure_compute_browser_filters.additional_properties = d
        return azure_compute_browser_filters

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
