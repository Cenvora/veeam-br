from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.e_storage_snapshot_vm_filters_order_column import (
    EStorageSnapshotVmFiltersOrderColumn,
)
from ...models.error import Error
from ...models.storage_snapshot_vms_result import StorageSnapshotVmsResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EStorageSnapshotVmFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: list[str] | Unset = UNSET,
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

    json_name_filter: list[str] | Unset = UNSET
    if not isinstance(name_filter, Unset):
        json_name_filter = name_filter

    params["nameFilter"] = json_name_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/storageInfrastructure/snapshots/{id}/vms".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | StorageSnapshotVmsResult | None:
    if response.status_code == 200:
        response_200 = StorageSnapshotVmsResult.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = Error.from_dict(response.json())

        return response_400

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
) -> Response[Error | StorageSnapshotVmsResult]:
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
    order_column: EStorageSnapshotVmFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: list[str] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | StorageSnapshotVmsResult]:
    """Get Storage Snapshot VMs

     The HTTP GET request to the `/api/v1/storageInfrastructure/snapshots/{id}/vms` endpoint gets an
    array of VMs contained in the storage snapshot that has the specified `id`.<p>**Available to**&#58;
    Backup Administrator, Backup Operator, Restore Operator, Backup Viewer.</p>

    Args:
        id (UUID):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EStorageSnapshotVmFiltersOrderColumn | Unset): Sorts VMs in a storage
            snapshot by one of the VM parameters.
        order_asc (bool | Unset):
        name_filter (list[str] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StorageSnapshotVmsResult]
    """

    kwargs = _get_kwargs(
        id=id,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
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
    order_column: EStorageSnapshotVmFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: list[str] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | StorageSnapshotVmsResult | None:
    """Get Storage Snapshot VMs

     The HTTP GET request to the `/api/v1/storageInfrastructure/snapshots/{id}/vms` endpoint gets an
    array of VMs contained in the storage snapshot that has the specified `id`.<p>**Available to**&#58;
    Backup Administrator, Backup Operator, Restore Operator, Backup Viewer.</p>

    Args:
        id (UUID):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EStorageSnapshotVmFiltersOrderColumn | Unset): Sorts VMs in a storage
            snapshot by one of the VM parameters.
        order_asc (bool | Unset):
        name_filter (list[str] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StorageSnapshotVmsResult
    """

    return sync_detailed(
        id=id,
        client=client,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EStorageSnapshotVmFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: list[str] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | StorageSnapshotVmsResult]:
    """Get Storage Snapshot VMs

     The HTTP GET request to the `/api/v1/storageInfrastructure/snapshots/{id}/vms` endpoint gets an
    array of VMs contained in the storage snapshot that has the specified `id`.<p>**Available to**&#58;
    Backup Administrator, Backup Operator, Restore Operator, Backup Viewer.</p>

    Args:
        id (UUID):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EStorageSnapshotVmFiltersOrderColumn | Unset): Sorts VMs in a storage
            snapshot by one of the VM parameters.
        order_asc (bool | Unset):
        name_filter (list[str] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StorageSnapshotVmsResult]
    """

    kwargs = _get_kwargs(
        id=id,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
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
    order_column: EStorageSnapshotVmFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: list[str] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | StorageSnapshotVmsResult | None:
    """Get Storage Snapshot VMs

     The HTTP GET request to the `/api/v1/storageInfrastructure/snapshots/{id}/vms` endpoint gets an
    array of VMs contained in the storage snapshot that has the specified `id`.<p>**Available to**&#58;
    Backup Administrator, Backup Operator, Restore Operator, Backup Viewer.</p>

    Args:
        id (UUID):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EStorageSnapshotVmFiltersOrderColumn | Unset): Sorts VMs in a storage
            snapshot by one of the VM parameters.
        order_asc (bool | Unset):
        name_filter (list[str] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StorageSnapshotVmsResult
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            x_api_version=x_api_version,
        )
    ).parsed
