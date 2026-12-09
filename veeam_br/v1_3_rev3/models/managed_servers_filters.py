from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_host_updates_state import EHostUpdatesState
from ..models.e_managed_server_state import EManagedServerState
from ..models.e_managed_server_type import EManagedServerType
from ..models.e_managed_servers_filters_order_column import (
    EManagedServersFiltersOrderColumn,
)
from ..models.e_vi_host_type import EViHostType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resource_tag_query import ResourceTagQuery


T = TypeVar("T", bound="ManagedServersFilters")


@_attrs_define
class ManagedServersFilters:
    """Filters for servers.

    Attributes:
        skip (int | Unset): Number of servers to skip.
        limit (int | Unset): Maximum number of servers to return.
        order_column (EManagedServersFiltersOrderColumn | Unset): Sorts servers by one of the server parameters.
        order_asc (bool | Unset): If `true`, sorts servers in ascending order by the `orderColumn` parameter.
        name_filter (str | Unset): Filters servers by the `nameFilter` pattern. The pattern can match any server
            parameter. To substitute one or more characters, use the asterisk (*) character at the beginning, at the end or
            both.
        type_filter (list[EManagedServerType] | Unset): Filters servers by server type. Only the types that this request
            can return are accepted&#58; `WindowsHost`, `LinuxHost`, `ViHost`, `CloudDirectorHost`, `HvServer`, `HvCluster`,
            `SCVMM`, `SmbV3Cluster`, `SmbV3StandaloneHost`, `VcfAutomation`, `RedHatOpenStackServer` and `VirtuozzoServer`.
            Any other `EManagedServerType` value is rejected with the `400` status code.
        vi_type_filter (EViHostType | Unset): Type of the VMware vSphere server.
        server_state_filter (EManagedServerState | Unset): Managed server state.
        updates_state_filter (list[EHostUpdatesState] | Unset): Filters Linux hosts by the state of updates. If you
            specify the filter, the response contains only Linux hosts in the specified states.
        include_nested_hosts (bool | Unset): If `true`, nested hosts (where the hypervisor is running inside a VM) are
            included in the selection. Default: False.
        skip_dedup_appliances (bool | Unset): If `true`, excludes Linux-based deduplication storage appliance hosts
            (such as ExaGrid, Quantum, Infinidat, Fujitsu) from the list. Default: False.
        resource_tag_query (ResourceTagQuery | Unset): Tag query. An object matches the query only if the object meets
            all conditions of the query. If the `conditions` array is empty, a `resourceTagQuery` filter does not filter
            objects, and the [Get Tag Assignments by Query](Resource-Tags#operation/GetResourceTagAssignments) request
            returns no entities.
    """

    skip: int | Unset = UNSET
    limit: int | Unset = UNSET
    order_column: EManagedServersFiltersOrderColumn | Unset = UNSET
    order_asc: bool | Unset = UNSET
    name_filter: str | Unset = UNSET
    type_filter: list[EManagedServerType] | Unset = UNSET
    vi_type_filter: EViHostType | Unset = UNSET
    server_state_filter: EManagedServerState | Unset = UNSET
    updates_state_filter: list[EHostUpdatesState] | Unset = UNSET
    include_nested_hosts: bool | Unset = False
    skip_dedup_appliances: bool | Unset = False
    resource_tag_query: ResourceTagQuery | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skip = self.skip

        limit = self.limit

        order_column: str | Unset = UNSET
        if not isinstance(self.order_column, Unset):
            order_column = self.order_column.value

        order_asc = self.order_asc

        name_filter = self.name_filter

        type_filter: list[str] | Unset = UNSET
        if not isinstance(self.type_filter, Unset):
            type_filter = []
            for type_filter_item_data in self.type_filter:
                type_filter_item = type_filter_item_data.value
                type_filter.append(type_filter_item)

        vi_type_filter: str | Unset = UNSET
        if not isinstance(self.vi_type_filter, Unset):
            vi_type_filter = self.vi_type_filter.value

        server_state_filter: str | Unset = UNSET
        if not isinstance(self.server_state_filter, Unset):
            server_state_filter = self.server_state_filter.value

        updates_state_filter: list[str] | Unset = UNSET
        if not isinstance(self.updates_state_filter, Unset):
            updates_state_filter = []
            for updates_state_filter_item_data in self.updates_state_filter:
                updates_state_filter_item = updates_state_filter_item_data.value
                updates_state_filter.append(updates_state_filter_item)

        include_nested_hosts = self.include_nested_hosts

        skip_dedup_appliances = self.skip_dedup_appliances

        resource_tag_query: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resource_tag_query, Unset):
            resource_tag_query = self.resource_tag_query.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if skip is not UNSET:
            field_dict["skip"] = skip
        if limit is not UNSET:
            field_dict["limit"] = limit
        if order_column is not UNSET:
            field_dict["orderColumn"] = order_column
        if order_asc is not UNSET:
            field_dict["orderAsc"] = order_asc
        if name_filter is not UNSET:
            field_dict["nameFilter"] = name_filter
        if type_filter is not UNSET:
            field_dict["typeFilter"] = type_filter
        if vi_type_filter is not UNSET:
            field_dict["viTypeFilter"] = vi_type_filter
        if server_state_filter is not UNSET:
            field_dict["serverStateFilter"] = server_state_filter
        if updates_state_filter is not UNSET:
            field_dict["updatesStateFilter"] = updates_state_filter
        if include_nested_hosts is not UNSET:
            field_dict["includeNestedHosts"] = include_nested_hosts
        if skip_dedup_appliances is not UNSET:
            field_dict["skipDedupAppliances"] = skip_dedup_appliances
        if resource_tag_query is not UNSET:
            field_dict["resourceTagQuery"] = resource_tag_query

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.resource_tag_query import ResourceTagQuery

        d = dict(src_dict)
        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        _order_column = d.pop("orderColumn", UNSET)
        order_column: EManagedServersFiltersOrderColumn | Unset
        if isinstance(_order_column, Unset):
            order_column = UNSET
        else:
            order_column = EManagedServersFiltersOrderColumn(_order_column)

        order_asc = d.pop("orderAsc", UNSET)

        name_filter = d.pop("nameFilter", UNSET)

        _type_filter = d.pop("typeFilter", UNSET)
        type_filter: list[EManagedServerType] | Unset = UNSET
        if _type_filter is not UNSET:
            type_filter = []
            for type_filter_item_data in _type_filter:
                type_filter_item = EManagedServerType(type_filter_item_data)

                type_filter.append(type_filter_item)

        _vi_type_filter = d.pop("viTypeFilter", UNSET)
        vi_type_filter: EViHostType | Unset
        if isinstance(_vi_type_filter, Unset):
            vi_type_filter = UNSET
        else:
            vi_type_filter = EViHostType(_vi_type_filter)

        _server_state_filter = d.pop("serverStateFilter", UNSET)
        server_state_filter: EManagedServerState | Unset
        if isinstance(_server_state_filter, Unset):
            server_state_filter = UNSET
        else:
            server_state_filter = EManagedServerState(_server_state_filter)

        _updates_state_filter = d.pop("updatesStateFilter", UNSET)
        updates_state_filter: list[EHostUpdatesState] | Unset = UNSET
        if _updates_state_filter is not UNSET:
            updates_state_filter = []
            for updates_state_filter_item_data in _updates_state_filter:
                updates_state_filter_item = EHostUpdatesState(
                    updates_state_filter_item_data
                )

                updates_state_filter.append(updates_state_filter_item)

        include_nested_hosts = d.pop("includeNestedHosts", UNSET)

        skip_dedup_appliances = d.pop("skipDedupAppliances", UNSET)

        _resource_tag_query = d.pop("resourceTagQuery", UNSET)
        resource_tag_query: ResourceTagQuery | Unset
        if isinstance(_resource_tag_query, Unset):
            resource_tag_query = UNSET
        else:
            resource_tag_query = ResourceTagQuery.from_dict(_resource_tag_query)

        managed_servers_filters = cls(
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            type_filter=type_filter,
            vi_type_filter=vi_type_filter,
            server_state_filter=server_state_filter,
            updates_state_filter=updates_state_filter,
            include_nested_hosts=include_nested_hosts,
            skip_dedup_appliances=skip_dedup_appliances,
            resource_tag_query=resource_tag_query,
        )

        managed_servers_filters.additional_properties = d
        return managed_servers_filters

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
