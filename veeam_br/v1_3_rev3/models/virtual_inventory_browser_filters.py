from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_inventory_permission_scope import EInventoryPermissionScope
from ..models.e_virtual_inventory_platform_type import EVirtualInventoryPlatformType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.filter_expression_model import FilterExpressionModel
    from ..models.pagination_filter import PaginationFilter
    from ..models.sort_expression_model import SortExpressionModel


T = TypeVar("T", bound="VirtualInventoryBrowserFilters")


@_attrs_define
class VirtualInventoryBrowserFilters:
    """Filters for browsing the entire infrastructure of a virtual platform.

    Attributes:
        platform (EVirtualInventoryPlatformType): Virtual platform whose infrastructure you want to browse.
        pagination (PaginationFilter | Unset): Pagination settings.
        filter_ (FilterExpressionModel | Unset): Filter settings.
        sorting (SortExpressionModel | Unset): Sorting settings.
        hierarchy_type (str | Unset): Hierarchy type. Specify a value depending on the selected `platform`&#58; <p> <ul>
            <li> For VMware vSphere&#58; *HostsAndClusters*, *DatastoresAndVms*, *HostsAndDatastores*, *VmsAndTemplates*,
            *VmsAndTags*, *Network* </li> <li> For VMware Cloud Director&#58; *VAppsAndVms*, *Network*, *StoragePolicies*,
            *Datastores* </li> <li> For Microsoft Hyper-V&#58; *HostsAndVms*, *HostsAndVolumes*, *Groups*, *Tags*, *Network*
            </li> </ul> For Nutanix AHV and Proxmox VE, the infrastructure is flat, and Veeam Backup & Replication ignores
            this property.
        permission_scope (EInventoryPermissionScope | Unset): Inventory permission scope.
    """

    platform: EVirtualInventoryPlatformType
    pagination: PaginationFilter | Unset = UNSET
    filter_: FilterExpressionModel | Unset = UNSET
    sorting: SortExpressionModel | Unset = UNSET
    hierarchy_type: str | Unset = UNSET
    permission_scope: EInventoryPermissionScope | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        platform = self.platform.value

        pagination: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pagination, Unset):
            pagination = self.pagination.to_dict()

        filter_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.filter_, Unset):
            filter_ = self.filter_.to_dict()

        sorting: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sorting, Unset):
            sorting = self.sorting.to_dict()

        hierarchy_type = self.hierarchy_type

        permission_scope: str | Unset = UNSET
        if not isinstance(self.permission_scope, Unset):
            permission_scope = self.permission_scope.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "platform": platform,
            }
        )
        if pagination is not UNSET:
            field_dict["pagination"] = pagination
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if sorting is not UNSET:
            field_dict["sorting"] = sorting
        if hierarchy_type is not UNSET:
            field_dict["hierarchyType"] = hierarchy_type
        if permission_scope is not UNSET:
            field_dict["permissionScope"] = permission_scope

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.filter_expression_model import FilterExpressionModel
        from ..models.pagination_filter import PaginationFilter
        from ..models.sort_expression_model import SortExpressionModel

        d = dict(src_dict)
        platform = EVirtualInventoryPlatformType(d.pop("platform"))

        _pagination = d.pop("pagination", UNSET)
        pagination: PaginationFilter | Unset
        if isinstance(_pagination, Unset):
            pagination = UNSET
        else:
            pagination = PaginationFilter.from_dict(_pagination)

        _filter_ = d.pop("filter", UNSET)
        filter_: FilterExpressionModel | Unset
        if isinstance(_filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = FilterExpressionModel.from_dict(_filter_)

        _sorting = d.pop("sorting", UNSET)
        sorting: SortExpressionModel | Unset
        if isinstance(_sorting, Unset):
            sorting = UNSET
        else:
            sorting = SortExpressionModel.from_dict(_sorting)

        hierarchy_type = d.pop("hierarchyType", UNSET)

        _permission_scope = d.pop("permissionScope", UNSET)
        permission_scope: EInventoryPermissionScope | Unset
        if isinstance(_permission_scope, Unset):
            permission_scope = UNSET
        else:
            permission_scope = EInventoryPermissionScope(_permission_scope)

        virtual_inventory_browser_filters = cls(
            platform=platform,
            pagination=pagination,
            filter_=filter_,
            sorting=sorting,
            hierarchy_type=hierarchy_type,
            permission_scope=permission_scope,
        )

        virtual_inventory_browser_filters.additional_properties = d
        return virtual_inventory_browser_filters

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
