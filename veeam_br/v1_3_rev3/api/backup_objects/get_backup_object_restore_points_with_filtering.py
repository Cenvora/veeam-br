import datetime
from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.e_object_restore_points_filters_order_column import (
    EObjectRestorePointsFiltersOrderColumn,
)
from ...models.e_platform_type import EPlatformType
from ...models.e_restore_point_type import ERestorePointType
from ...models.e_suspicious_activity_severity import ESuspiciousActivitySeverity
from ...models.error import Error
from ...models.object_restore_points_result import ObjectRestorePointsResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EObjectRestorePointsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    platform_name_filter: EPlatformType | Unset = UNSET,
    platform_id_filter: UUID | Unset = UNSET,
    backup_id_filter: UUID | Unset = UNSET,
    backup_object_id_filter: UUID | Unset = UNSET,
    malware_status_filter: list[ESuspiciousActivitySeverity] | Unset = UNSET,
    is_corrupted_filter: bool | Unset = UNSET,
    is_incomplete_filter: bool | Unset = UNSET,
    type_filter: list[ERestorePointType] | Unset = UNSET,
    exclude_snapshot_type_filter: list[int] | Unset = UNSET,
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

    json_created_after_filter: str | Unset = UNSET
    if not isinstance(created_after_filter, Unset):
        json_created_after_filter = created_after_filter.isoformat()
    params["createdAfterFilter"] = json_created_after_filter

    json_created_before_filter: str | Unset = UNSET
    if not isinstance(created_before_filter, Unset):
        json_created_before_filter = created_before_filter.isoformat()
    params["createdBeforeFilter"] = json_created_before_filter

    params["nameFilter"] = name_filter

    json_platform_name_filter: str | Unset = UNSET
    if not isinstance(platform_name_filter, Unset):
        json_platform_name_filter = platform_name_filter.value

    params["platformNameFilter"] = json_platform_name_filter

    json_platform_id_filter: str | Unset = UNSET
    if not isinstance(platform_id_filter, Unset):
        json_platform_id_filter = str(platform_id_filter)
    params["platformIdFilter"] = json_platform_id_filter

    json_backup_id_filter: str | Unset = UNSET
    if not isinstance(backup_id_filter, Unset):
        json_backup_id_filter = str(backup_id_filter)
    params["backupIdFilter"] = json_backup_id_filter

    json_backup_object_id_filter: str | Unset = UNSET
    if not isinstance(backup_object_id_filter, Unset):
        json_backup_object_id_filter = str(backup_object_id_filter)
    params["backupObjectIdFilter"] = json_backup_object_id_filter

    json_malware_status_filter: list[str] | Unset = UNSET
    if not isinstance(malware_status_filter, Unset):
        json_malware_status_filter = []
        for malware_status_filter_item_data in malware_status_filter:
            malware_status_filter_item = malware_status_filter_item_data.value
            json_malware_status_filter.append(malware_status_filter_item)

    params["malwareStatusFilter"] = json_malware_status_filter

    params["isCorruptedFilter"] = is_corrupted_filter

    params["isIncompleteFilter"] = is_incomplete_filter

    json_type_filter: list[str] | Unset = UNSET
    if not isinstance(type_filter, Unset):
        json_type_filter = []
        for type_filter_item_data in type_filter:
            type_filter_item = type_filter_item_data.value
            json_type_filter.append(type_filter_item)

    params["typeFilter"] = json_type_filter

    json_exclude_snapshot_type_filter: list[int] | Unset = UNSET
    if not isinstance(exclude_snapshot_type_filter, Unset):
        json_exclude_snapshot_type_filter = exclude_snapshot_type_filter

    params["excludeSnapshotTypeFilter"] = json_exclude_snapshot_type_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/backupObjects/{id}/restorePoints".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ObjectRestorePointsResult | None:
    if response.status_code == 200:
        response_200 = ObjectRestorePointsResult.from_dict(response.json())

        return response_200

    if response.status_code == 401:
        response_401 = Error.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = Error.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = Error.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | ObjectRestorePointsResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EObjectRestorePointsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    platform_name_filter: EPlatformType | Unset = UNSET,
    platform_id_filter: UUID | Unset = UNSET,
    backup_id_filter: UUID | Unset = UNSET,
    backup_object_id_filter: UUID | Unset = UNSET,
    malware_status_filter: list[ESuspiciousActivitySeverity] | Unset = UNSET,
    is_corrupted_filter: bool | Unset = UNSET,
    is_incomplete_filter: bool | Unset = UNSET,
    type_filter: list[ERestorePointType] | Unset = UNSET,
    exclude_snapshot_type_filter: list[int] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ObjectRestorePointsResult]:
    """Get Restore Points

     The HTTP GET request to the `/api/v1/backupObjects/{id}/restorePoints` endpoint gets an array of
    restore points of a backup object that has the specified `id`.<p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to custom roles that
    have backup or restore permissions.</p>

    Args:
        id (UUID):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EObjectRestorePointsFiltersOrderColumn | Unset): Sorts restore points by one
            of the restore point parameters.
        order_asc (bool | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        name_filter (str | Unset):
        platform_name_filter (EPlatformType | Unset): Platform type.<p>`Test` is the platform of
            SureBackup content scan job (`SureBackupContentScan`) — backup verification and content
            scanning with antivirus software or YARA rules.</p>
        platform_id_filter (UUID | Unset):
        backup_id_filter (UUID | Unset):
        backup_object_id_filter (UUID | Unset):
        malware_status_filter (list[ESuspiciousActivitySeverity] | Unset):
        is_corrupted_filter (bool | Unset):
        is_incomplete_filter (bool | Unset):
        type_filter (list[ERestorePointType] | Unset):
        exclude_snapshot_type_filter (list[int] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ObjectRestorePointsResult]
    """

    kwargs = _get_kwargs(
        id=id,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        created_after_filter=created_after_filter,
        created_before_filter=created_before_filter,
        name_filter=name_filter,
        platform_name_filter=platform_name_filter,
        platform_id_filter=platform_id_filter,
        backup_id_filter=backup_id_filter,
        backup_object_id_filter=backup_object_id_filter,
        malware_status_filter=malware_status_filter,
        is_corrupted_filter=is_corrupted_filter,
        is_incomplete_filter=is_incomplete_filter,
        type_filter=type_filter,
        exclude_snapshot_type_filter=exclude_snapshot_type_filter,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EObjectRestorePointsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    platform_name_filter: EPlatformType | Unset = UNSET,
    platform_id_filter: UUID | Unset = UNSET,
    backup_id_filter: UUID | Unset = UNSET,
    backup_object_id_filter: UUID | Unset = UNSET,
    malware_status_filter: list[ESuspiciousActivitySeverity] | Unset = UNSET,
    is_corrupted_filter: bool | Unset = UNSET,
    is_incomplete_filter: bool | Unset = UNSET,
    type_filter: list[ERestorePointType] | Unset = UNSET,
    exclude_snapshot_type_filter: list[int] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | ObjectRestorePointsResult | None:
    """Get Restore Points

     The HTTP GET request to the `/api/v1/backupObjects/{id}/restorePoints` endpoint gets an array of
    restore points of a backup object that has the specified `id`.<p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to custom roles that
    have backup or restore permissions.</p>

    Args:
        id (UUID):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EObjectRestorePointsFiltersOrderColumn | Unset): Sorts restore points by one
            of the restore point parameters.
        order_asc (bool | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        name_filter (str | Unset):
        platform_name_filter (EPlatformType | Unset): Platform type.<p>`Test` is the platform of
            SureBackup content scan job (`SureBackupContentScan`) — backup verification and content
            scanning with antivirus software or YARA rules.</p>
        platform_id_filter (UUID | Unset):
        backup_id_filter (UUID | Unset):
        backup_object_id_filter (UUID | Unset):
        malware_status_filter (list[ESuspiciousActivitySeverity] | Unset):
        is_corrupted_filter (bool | Unset):
        is_incomplete_filter (bool | Unset):
        type_filter (list[ERestorePointType] | Unset):
        exclude_snapshot_type_filter (list[int] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ObjectRestorePointsResult
    """

    return sync_detailed(
        id=id,
        client=client,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        created_after_filter=created_after_filter,
        created_before_filter=created_before_filter,
        name_filter=name_filter,
        platform_name_filter=platform_name_filter,
        platform_id_filter=platform_id_filter,
        backup_id_filter=backup_id_filter,
        backup_object_id_filter=backup_object_id_filter,
        malware_status_filter=malware_status_filter,
        is_corrupted_filter=is_corrupted_filter,
        is_incomplete_filter=is_incomplete_filter,
        type_filter=type_filter,
        exclude_snapshot_type_filter=exclude_snapshot_type_filter,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EObjectRestorePointsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    platform_name_filter: EPlatformType | Unset = UNSET,
    platform_id_filter: UUID | Unset = UNSET,
    backup_id_filter: UUID | Unset = UNSET,
    backup_object_id_filter: UUID | Unset = UNSET,
    malware_status_filter: list[ESuspiciousActivitySeverity] | Unset = UNSET,
    is_corrupted_filter: bool | Unset = UNSET,
    is_incomplete_filter: bool | Unset = UNSET,
    type_filter: list[ERestorePointType] | Unset = UNSET,
    exclude_snapshot_type_filter: list[int] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ObjectRestorePointsResult]:
    """Get Restore Points

     The HTTP GET request to the `/api/v1/backupObjects/{id}/restorePoints` endpoint gets an array of
    restore points of a backup object that has the specified `id`.<p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to custom roles that
    have backup or restore permissions.</p>

    Args:
        id (UUID):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EObjectRestorePointsFiltersOrderColumn | Unset): Sorts restore points by one
            of the restore point parameters.
        order_asc (bool | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        name_filter (str | Unset):
        platform_name_filter (EPlatformType | Unset): Platform type.<p>`Test` is the platform of
            SureBackup content scan job (`SureBackupContentScan`) — backup verification and content
            scanning with antivirus software or YARA rules.</p>
        platform_id_filter (UUID | Unset):
        backup_id_filter (UUID | Unset):
        backup_object_id_filter (UUID | Unset):
        malware_status_filter (list[ESuspiciousActivitySeverity] | Unset):
        is_corrupted_filter (bool | Unset):
        is_incomplete_filter (bool | Unset):
        type_filter (list[ERestorePointType] | Unset):
        exclude_snapshot_type_filter (list[int] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ObjectRestorePointsResult]
    """

    kwargs = _get_kwargs(
        id=id,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        created_after_filter=created_after_filter,
        created_before_filter=created_before_filter,
        name_filter=name_filter,
        platform_name_filter=platform_name_filter,
        platform_id_filter=platform_id_filter,
        backup_id_filter=backup_id_filter,
        backup_object_id_filter=backup_object_id_filter,
        malware_status_filter=malware_status_filter,
        is_corrupted_filter=is_corrupted_filter,
        is_incomplete_filter=is_incomplete_filter,
        type_filter=type_filter,
        exclude_snapshot_type_filter=exclude_snapshot_type_filter,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EObjectRestorePointsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    platform_name_filter: EPlatformType | Unset = UNSET,
    platform_id_filter: UUID | Unset = UNSET,
    backup_id_filter: UUID | Unset = UNSET,
    backup_object_id_filter: UUID | Unset = UNSET,
    malware_status_filter: list[ESuspiciousActivitySeverity] | Unset = UNSET,
    is_corrupted_filter: bool | Unset = UNSET,
    is_incomplete_filter: bool | Unset = UNSET,
    type_filter: list[ERestorePointType] | Unset = UNSET,
    exclude_snapshot_type_filter: list[int] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | ObjectRestorePointsResult | None:
    """Get Restore Points

     The HTTP GET request to the `/api/v1/backupObjects/{id}/restorePoints` endpoint gets an array of
    restore points of a backup object that has the specified `id`.<p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to custom roles that
    have backup or restore permissions.</p>

    Args:
        id (UUID):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EObjectRestorePointsFiltersOrderColumn | Unset): Sorts restore points by one
            of the restore point parameters.
        order_asc (bool | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        name_filter (str | Unset):
        platform_name_filter (EPlatformType | Unset): Platform type.<p>`Test` is the platform of
            SureBackup content scan job (`SureBackupContentScan`) — backup verification and content
            scanning with antivirus software or YARA rules.</p>
        platform_id_filter (UUID | Unset):
        backup_id_filter (UUID | Unset):
        backup_object_id_filter (UUID | Unset):
        malware_status_filter (list[ESuspiciousActivitySeverity] | Unset):
        is_corrupted_filter (bool | Unset):
        is_incomplete_filter (bool | Unset):
        type_filter (list[ERestorePointType] | Unset):
        exclude_snapshot_type_filter (list[int] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ObjectRestorePointsResult
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            created_after_filter=created_after_filter,
            created_before_filter=created_before_filter,
            name_filter=name_filter,
            platform_name_filter=platform_name_filter,
            platform_id_filter=platform_id_filter,
            backup_id_filter=backup_id_filter,
            backup_object_id_filter=backup_object_id_filter,
            malware_status_filter=malware_status_filter,
            is_corrupted_filter=is_corrupted_filter,
            is_incomplete_filter=is_incomplete_filter,
            type_filter=type_filter,
            exclude_snapshot_type_filter=exclude_snapshot_type_filter,
            x_api_version=x_api_version,
        )
    ).parsed
