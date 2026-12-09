from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_cdp_failover_restriction_type import ECdpFailoverRestrictionType
from ..models.e_cdp_replica_type import ECdpReplicaType
from ..models.e_replica_state import EReplicaState
from ..models.e_replicas_filters_order_column import EReplicasFiltersOrderColumn
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resource_tag_query import ResourceTagQuery


T = TypeVar("T", bound="ReplicasFilters")


@_attrs_define
class ReplicasFilters:
    """Filters for replicas.

    Attributes:
        skip (int | Unset): Number of replicas to skip.
        limit (int | Unset): Maximum number of replicas to return.
        order_column (EReplicasFiltersOrderColumn | Unset): Sorts replicas by one of the replica parameters.
        order_asc (bool | Unset): If `true`, sorts replicas in ascending order by the `orderColumn` parameter.
        name_filter (str | Unset): Filters replicas by the `nameFilter` pattern. The pattern can match any replica
            parameter. To substitute one or more characters, use the asterisk (*) character at the beginning, at the end or
            both.
        created_after_filter (datetime.datetime | Unset): Returns replicas that are created after the specified date and
            time.
        created_before_filter (datetime.datetime | Unset): Returns replicas that are created before the specified date
            and time.
        platform_id_filter (UUID | Unset): Filters replicas by ID of the backup object platform.
        job_id_filter (UUID | Unset): Filters replicas by ID of the parent job.
        policy_unique_id_filter (str | Unset): Filters replicas by the unique ID of the retention policy.
        state_filter (EReplicaState | Unset): Replica state.
        cdp_replica_type_filter (ECdpReplicaType | Unset): CDP replica type.
        last_point_created_after_filter (datetime.datetime | Unset): Returns replicas whose last restore point was
            created after the specified date and time. The filter applies only to CDP replicas.
        last_point_created_before_filter (datetime.datetime | Unset): Returns replicas whose last restore point was
            created before the specified date and time. The filter applies only to CDP replicas.
        failover_restriction_type_filter (ECdpFailoverRestrictionType | Unset): Failover restriction type.

            | Enum Value | Description |
            |---|---|
            | Unrestricted | The replica is in the regular failover state. Replication is stopped. |
            | Restricted | The replica is in the test failover state. Replication continues. You cannot fail back or
            permanently fail over the replica. |
        original_location_filter (str | Unset): Filters CDP replicas by the name of the original location (the protected
            source workload).
        replica_location_filter (str | Unset): Filters CDP replicas by the name of the replica location (the server that
            hosts the replica).
        resource_tag_query (ResourceTagQuery | Unset): Tag query. An object matches the query only if the object meets
            all conditions of the query. If the `conditions` array is empty, a `resourceTagQuery` filter does not filter
            objects, and the [Get Tag Assignments by Query](Resource-Tags#operation/GetResourceTagAssignments) request
            returns no entities.
    """

    skip: int | Unset = UNSET
    limit: int | Unset = UNSET
    order_column: EReplicasFiltersOrderColumn | Unset = UNSET
    order_asc: bool | Unset = UNSET
    name_filter: str | Unset = UNSET
    created_after_filter: datetime.datetime | Unset = UNSET
    created_before_filter: datetime.datetime | Unset = UNSET
    platform_id_filter: UUID | Unset = UNSET
    job_id_filter: UUID | Unset = UNSET
    policy_unique_id_filter: str | Unset = UNSET
    state_filter: EReplicaState | Unset = UNSET
    cdp_replica_type_filter: ECdpReplicaType | Unset = UNSET
    last_point_created_after_filter: datetime.datetime | Unset = UNSET
    last_point_created_before_filter: datetime.datetime | Unset = UNSET
    failover_restriction_type_filter: ECdpFailoverRestrictionType | Unset = UNSET
    original_location_filter: str | Unset = UNSET
    replica_location_filter: str | Unset = UNSET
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

        created_after_filter: str | Unset = UNSET
        if not isinstance(self.created_after_filter, Unset):
            created_after_filter = self.created_after_filter.isoformat()

        created_before_filter: str | Unset = UNSET
        if not isinstance(self.created_before_filter, Unset):
            created_before_filter = self.created_before_filter.isoformat()

        platform_id_filter: str | Unset = UNSET
        if not isinstance(self.platform_id_filter, Unset):
            platform_id_filter = str(self.platform_id_filter)

        job_id_filter: str | Unset = UNSET
        if not isinstance(self.job_id_filter, Unset):
            job_id_filter = str(self.job_id_filter)

        policy_unique_id_filter = self.policy_unique_id_filter

        state_filter: str | Unset = UNSET
        if not isinstance(self.state_filter, Unset):
            state_filter = self.state_filter.value

        cdp_replica_type_filter: str | Unset = UNSET
        if not isinstance(self.cdp_replica_type_filter, Unset):
            cdp_replica_type_filter = self.cdp_replica_type_filter.value

        last_point_created_after_filter: str | Unset = UNSET
        if not isinstance(self.last_point_created_after_filter, Unset):
            last_point_created_after_filter = (
                self.last_point_created_after_filter.isoformat()
            )

        last_point_created_before_filter: str | Unset = UNSET
        if not isinstance(self.last_point_created_before_filter, Unset):
            last_point_created_before_filter = (
                self.last_point_created_before_filter.isoformat()
            )

        failover_restriction_type_filter: str | Unset = UNSET
        if not isinstance(self.failover_restriction_type_filter, Unset):
            failover_restriction_type_filter = (
                self.failover_restriction_type_filter.value
            )

        original_location_filter = self.original_location_filter

        replica_location_filter = self.replica_location_filter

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
        if created_after_filter is not UNSET:
            field_dict["createdAfterFilter"] = created_after_filter
        if created_before_filter is not UNSET:
            field_dict["createdBeforeFilter"] = created_before_filter
        if platform_id_filter is not UNSET:
            field_dict["platformIdFilter"] = platform_id_filter
        if job_id_filter is not UNSET:
            field_dict["jobIdFilter"] = job_id_filter
        if policy_unique_id_filter is not UNSET:
            field_dict["policyUniqueIdFilter"] = policy_unique_id_filter
        if state_filter is not UNSET:
            field_dict["stateFilter"] = state_filter
        if cdp_replica_type_filter is not UNSET:
            field_dict["cdpReplicaTypeFilter"] = cdp_replica_type_filter
        if last_point_created_after_filter is not UNSET:
            field_dict["lastPointCreatedAfterFilter"] = last_point_created_after_filter
        if last_point_created_before_filter is not UNSET:
            field_dict["lastPointCreatedBeforeFilter"] = (
                last_point_created_before_filter
            )
        if failover_restriction_type_filter is not UNSET:
            field_dict["failoverRestrictionTypeFilter"] = (
                failover_restriction_type_filter
            )
        if original_location_filter is not UNSET:
            field_dict["originalLocationFilter"] = original_location_filter
        if replica_location_filter is not UNSET:
            field_dict["replicaLocationFilter"] = replica_location_filter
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
        order_column: EReplicasFiltersOrderColumn | Unset
        if isinstance(_order_column, Unset):
            order_column = UNSET
        else:
            order_column = EReplicasFiltersOrderColumn(_order_column)

        order_asc = d.pop("orderAsc", UNSET)

        name_filter = d.pop("nameFilter", UNSET)

        _created_after_filter = d.pop("createdAfterFilter", UNSET)
        created_after_filter: datetime.datetime | Unset
        if isinstance(_created_after_filter, Unset):
            created_after_filter = UNSET
        else:
            created_after_filter = datetime.datetime.fromisoformat(
                _created_after_filter
            )

        _created_before_filter = d.pop("createdBeforeFilter", UNSET)
        created_before_filter: datetime.datetime | Unset
        if isinstance(_created_before_filter, Unset):
            created_before_filter = UNSET
        else:
            created_before_filter = datetime.datetime.fromisoformat(
                _created_before_filter
            )

        _platform_id_filter = d.pop("platformIdFilter", UNSET)
        platform_id_filter: UUID | Unset
        if isinstance(_platform_id_filter, Unset):
            platform_id_filter = UNSET
        else:
            platform_id_filter = UUID(_platform_id_filter)

        _job_id_filter = d.pop("jobIdFilter", UNSET)
        job_id_filter: UUID | Unset
        if isinstance(_job_id_filter, Unset):
            job_id_filter = UNSET
        else:
            job_id_filter = UUID(_job_id_filter)

        policy_unique_id_filter = d.pop("policyUniqueIdFilter", UNSET)

        _state_filter = d.pop("stateFilter", UNSET)
        state_filter: EReplicaState | Unset
        if isinstance(_state_filter, Unset):
            state_filter = UNSET
        else:
            state_filter = EReplicaState(_state_filter)

        _cdp_replica_type_filter = d.pop("cdpReplicaTypeFilter", UNSET)
        cdp_replica_type_filter: ECdpReplicaType | Unset
        if isinstance(_cdp_replica_type_filter, Unset):
            cdp_replica_type_filter = UNSET
        else:
            cdp_replica_type_filter = ECdpReplicaType(_cdp_replica_type_filter)

        _last_point_created_after_filter = d.pop("lastPointCreatedAfterFilter", UNSET)
        last_point_created_after_filter: datetime.datetime | Unset
        if isinstance(_last_point_created_after_filter, Unset):
            last_point_created_after_filter = UNSET
        else:
            last_point_created_after_filter = datetime.datetime.fromisoformat(
                _last_point_created_after_filter
            )

        _last_point_created_before_filter = d.pop("lastPointCreatedBeforeFilter", UNSET)
        last_point_created_before_filter: datetime.datetime | Unset
        if isinstance(_last_point_created_before_filter, Unset):
            last_point_created_before_filter = UNSET
        else:
            last_point_created_before_filter = datetime.datetime.fromisoformat(
                _last_point_created_before_filter
            )

        _failover_restriction_type_filter = d.pop(
            "failoverRestrictionTypeFilter", UNSET
        )
        failover_restriction_type_filter: ECdpFailoverRestrictionType | Unset
        if isinstance(_failover_restriction_type_filter, Unset):
            failover_restriction_type_filter = UNSET
        else:
            failover_restriction_type_filter = ECdpFailoverRestrictionType(
                _failover_restriction_type_filter
            )

        original_location_filter = d.pop("originalLocationFilter", UNSET)

        replica_location_filter = d.pop("replicaLocationFilter", UNSET)

        _resource_tag_query = d.pop("resourceTagQuery", UNSET)
        resource_tag_query: ResourceTagQuery | Unset
        if isinstance(_resource_tag_query, Unset):
            resource_tag_query = UNSET
        else:
            resource_tag_query = ResourceTagQuery.from_dict(_resource_tag_query)

        replicas_filters = cls(
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            created_after_filter=created_after_filter,
            created_before_filter=created_before_filter,
            platform_id_filter=platform_id_filter,
            job_id_filter=job_id_filter,
            policy_unique_id_filter=policy_unique_id_filter,
            state_filter=state_filter,
            cdp_replica_type_filter=cdp_replica_type_filter,
            last_point_created_after_filter=last_point_created_after_filter,
            last_point_created_before_filter=last_point_created_before_filter,
            failover_restriction_type_filter=failover_restriction_type_filter,
            original_location_filter=original_location_filter,
            replica_location_filter=replica_location_filter,
            resource_tag_query=resource_tag_query,
        )

        replicas_filters.additional_properties = d
        return replicas_filters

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
