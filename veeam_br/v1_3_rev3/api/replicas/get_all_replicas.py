import datetime
from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.e_cdp_failover_restriction_type import ECdpFailoverRestrictionType
from ...models.e_cdp_replica_type import ECdpReplicaType
from ...models.e_replicas_filters_order_column import EReplicasFiltersOrderColumn
from ...models.error import Error
from ...models.replicas_result import ReplicasResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EReplicasFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    platform_id_filter: UUID | Unset = UNSET,
    job_id_filter: UUID | Unset = UNSET,
    policy_unique_id_filter: str | Unset = UNSET,
    state_filter: str | Unset = UNSET,
    cdp_replica_type_filter: ECdpReplicaType | Unset = UNSET,
    last_point_created_after_filter: datetime.datetime | Unset = UNSET,
    last_point_created_before_filter: datetime.datetime | Unset = UNSET,
    failover_restriction_type_filter: ECdpFailoverRestrictionType | Unset = UNSET,
    original_location_filter: str | Unset = UNSET,
    replica_location_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["skip"] = skip

    params["limit"] = limit

    json_order_column: str | Unset = UNSET
    if not isinstance(order_column, Unset):
        json_order_column = order_column.value

    params["orderColumn"] = json_order_column

    params["orderAsc"] = order_asc

    params["nameFilter"] = name_filter

    json_created_after_filter: str | Unset = UNSET
    if not isinstance(created_after_filter, Unset):
        json_created_after_filter = created_after_filter.isoformat()
    params["createdAfterFilter"] = json_created_after_filter

    json_created_before_filter: str | Unset = UNSET
    if not isinstance(created_before_filter, Unset):
        json_created_before_filter = created_before_filter.isoformat()
    params["createdBeforeFilter"] = json_created_before_filter

    json_platform_id_filter: str | Unset = UNSET
    if not isinstance(platform_id_filter, Unset):
        json_platform_id_filter = str(platform_id_filter)
    params["platformIdFilter"] = json_platform_id_filter

    json_job_id_filter: str | Unset = UNSET
    if not isinstance(job_id_filter, Unset):
        json_job_id_filter = str(job_id_filter)
    params["jobIdFilter"] = json_job_id_filter

    params["policyUniqueIdFilter"] = policy_unique_id_filter

    params["stateFilter"] = state_filter

    json_cdp_replica_type_filter: str | Unset = UNSET
    if not isinstance(cdp_replica_type_filter, Unset):
        json_cdp_replica_type_filter = cdp_replica_type_filter.value

    params["cdpReplicaTypeFilter"] = json_cdp_replica_type_filter

    json_last_point_created_after_filter: str | Unset = UNSET
    if not isinstance(last_point_created_after_filter, Unset):
        json_last_point_created_after_filter = (
            last_point_created_after_filter.isoformat()
        )
    params["lastPointCreatedAfterFilter"] = json_last_point_created_after_filter

    json_last_point_created_before_filter: str | Unset = UNSET
    if not isinstance(last_point_created_before_filter, Unset):
        json_last_point_created_before_filter = (
            last_point_created_before_filter.isoformat()
        )
    params["lastPointCreatedBeforeFilter"] = json_last_point_created_before_filter

    json_failover_restriction_type_filter: str | Unset = UNSET
    if not isinstance(failover_restriction_type_filter, Unset):
        json_failover_restriction_type_filter = failover_restriction_type_filter.value

    params["failoverRestrictionTypeFilter"] = json_failover_restriction_type_filter

    params["originalLocationFilter"] = original_location_filter

    params["replicaLocationFilter"] = replica_location_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/replicas",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ReplicasResult | None:
    if response.status_code == 200:
        response_200 = ReplicasResult.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ReplicasResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EReplicasFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    platform_id_filter: UUID | Unset = UNSET,
    job_id_filter: UUID | Unset = UNSET,
    policy_unique_id_filter: str | Unset = UNSET,
    state_filter: str | Unset = UNSET,
    cdp_replica_type_filter: ECdpReplicaType | Unset = UNSET,
    last_point_created_after_filter: datetime.datetime | Unset = UNSET,
    last_point_created_before_filter: datetime.datetime | Unset = UNSET,
    failover_restriction_type_filter: ECdpFailoverRestrictionType | Unset = UNSET,
    original_location_filter: str | Unset = UNSET,
    replica_location_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ReplicasResult]:
    """Get All Replicas

     The HTTP GET request to the `/api/v1/replicas` endpoint gets an array of all replicas that are
    created on the backup server.<p>**Available to**&#58; Backup Administrator, Restore Operator. Also
    available to custom roles that have restore permissions.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EReplicasFiltersOrderColumn | Unset): Sorts replicas by one of the replica
            parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        platform_id_filter (UUID | Unset):
        job_id_filter (UUID | Unset):
        policy_unique_id_filter (str | Unset):
        state_filter (str | Unset):
        cdp_replica_type_filter (ECdpReplicaType | Unset): CDP replica type.
        last_point_created_after_filter (datetime.datetime | Unset):
        last_point_created_before_filter (datetime.datetime | Unset):
        failover_restriction_type_filter (ECdpFailoverRestrictionType | Unset): Failover
            restriction type.

            | Enum Value | Description |
            |---|---|
            | Unrestricted | The replica is in the regular failover state. Replication is stopped. |
            | Restricted | The replica is in the test failover state. Replication continues. You
            cannot fail back or permanently fail over the replica. |
        original_location_filter (str | Unset):
        replica_location_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReplicasResult]
    """

    kwargs = _get_kwargs(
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
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EReplicasFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    platform_id_filter: UUID | Unset = UNSET,
    job_id_filter: UUID | Unset = UNSET,
    policy_unique_id_filter: str | Unset = UNSET,
    state_filter: str | Unset = UNSET,
    cdp_replica_type_filter: ECdpReplicaType | Unset = UNSET,
    last_point_created_after_filter: datetime.datetime | Unset = UNSET,
    last_point_created_before_filter: datetime.datetime | Unset = UNSET,
    failover_restriction_type_filter: ECdpFailoverRestrictionType | Unset = UNSET,
    original_location_filter: str | Unset = UNSET,
    replica_location_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | ReplicasResult | None:
    """Get All Replicas

     The HTTP GET request to the `/api/v1/replicas` endpoint gets an array of all replicas that are
    created on the backup server.<p>**Available to**&#58; Backup Administrator, Restore Operator. Also
    available to custom roles that have restore permissions.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EReplicasFiltersOrderColumn | Unset): Sorts replicas by one of the replica
            parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        platform_id_filter (UUID | Unset):
        job_id_filter (UUID | Unset):
        policy_unique_id_filter (str | Unset):
        state_filter (str | Unset):
        cdp_replica_type_filter (ECdpReplicaType | Unset): CDP replica type.
        last_point_created_after_filter (datetime.datetime | Unset):
        last_point_created_before_filter (datetime.datetime | Unset):
        failover_restriction_type_filter (ECdpFailoverRestrictionType | Unset): Failover
            restriction type.

            | Enum Value | Description |
            |---|---|
            | Unrestricted | The replica is in the regular failover state. Replication is stopped. |
            | Restricted | The replica is in the test failover state. Replication continues. You
            cannot fail back or permanently fail over the replica. |
        original_location_filter (str | Unset):
        replica_location_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReplicasResult
    """

    return sync_detailed(
        client=client,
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
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EReplicasFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    platform_id_filter: UUID | Unset = UNSET,
    job_id_filter: UUID | Unset = UNSET,
    policy_unique_id_filter: str | Unset = UNSET,
    state_filter: str | Unset = UNSET,
    cdp_replica_type_filter: ECdpReplicaType | Unset = UNSET,
    last_point_created_after_filter: datetime.datetime | Unset = UNSET,
    last_point_created_before_filter: datetime.datetime | Unset = UNSET,
    failover_restriction_type_filter: ECdpFailoverRestrictionType | Unset = UNSET,
    original_location_filter: str | Unset = UNSET,
    replica_location_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ReplicasResult]:
    """Get All Replicas

     The HTTP GET request to the `/api/v1/replicas` endpoint gets an array of all replicas that are
    created on the backup server.<p>**Available to**&#58; Backup Administrator, Restore Operator. Also
    available to custom roles that have restore permissions.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EReplicasFiltersOrderColumn | Unset): Sorts replicas by one of the replica
            parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        platform_id_filter (UUID | Unset):
        job_id_filter (UUID | Unset):
        policy_unique_id_filter (str | Unset):
        state_filter (str | Unset):
        cdp_replica_type_filter (ECdpReplicaType | Unset): CDP replica type.
        last_point_created_after_filter (datetime.datetime | Unset):
        last_point_created_before_filter (datetime.datetime | Unset):
        failover_restriction_type_filter (ECdpFailoverRestrictionType | Unset): Failover
            restriction type.

            | Enum Value | Description |
            |---|---|
            | Unrestricted | The replica is in the regular failover state. Replication is stopped. |
            | Restricted | The replica is in the test failover state. Replication continues. You
            cannot fail back or permanently fail over the replica. |
        original_location_filter (str | Unset):
        replica_location_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ReplicasResult]
    """

    kwargs = _get_kwargs(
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
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EReplicasFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    platform_id_filter: UUID | Unset = UNSET,
    job_id_filter: UUID | Unset = UNSET,
    policy_unique_id_filter: str | Unset = UNSET,
    state_filter: str | Unset = UNSET,
    cdp_replica_type_filter: ECdpReplicaType | Unset = UNSET,
    last_point_created_after_filter: datetime.datetime | Unset = UNSET,
    last_point_created_before_filter: datetime.datetime | Unset = UNSET,
    failover_restriction_type_filter: ECdpFailoverRestrictionType | Unset = UNSET,
    original_location_filter: str | Unset = UNSET,
    replica_location_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | ReplicasResult | None:
    """Get All Replicas

     The HTTP GET request to the `/api/v1/replicas` endpoint gets an array of all replicas that are
    created on the backup server.<p>**Available to**&#58; Backup Administrator, Restore Operator. Also
    available to custom roles that have restore permissions.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EReplicasFiltersOrderColumn | Unset): Sorts replicas by one of the replica
            parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        platform_id_filter (UUID | Unset):
        job_id_filter (UUID | Unset):
        policy_unique_id_filter (str | Unset):
        state_filter (str | Unset):
        cdp_replica_type_filter (ECdpReplicaType | Unset): CDP replica type.
        last_point_created_after_filter (datetime.datetime | Unset):
        last_point_created_before_filter (datetime.datetime | Unset):
        failover_restriction_type_filter (ECdpFailoverRestrictionType | Unset): Failover
            restriction type.

            | Enum Value | Description |
            |---|---|
            | Unrestricted | The replica is in the regular failover state. Replication is stopped. |
            | Restricted | The replica is in the test failover state. Replication continues. You
            cannot fail back or permanently fail over the replica. |
        original_location_filter (str | Unset):
        replica_location_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ReplicasResult
    """

    return (
        await asyncio_detailed(
            client=client,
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
            x_api_version=x_api_version,
        )
    ).parsed
