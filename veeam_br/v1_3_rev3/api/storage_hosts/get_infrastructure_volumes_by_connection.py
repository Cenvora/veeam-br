from http import HTTPStatus
from typing import Any
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.e_storage_infrastructure_volume_filters_order_column import (
    EStorageInfrastructureVolumeFiltersOrderColumn,
)
from ...models.error import Error
from ...models.storage_infrastructure_volumes_result import (
    StorageInfrastructureVolumesResult,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    storage_plugin_id: UUID,
    connection_point: str,
    credentials_id: UUID,
    port: int,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EStorageInfrastructureVolumeFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    json_storage_plugin_id = str(storage_plugin_id)
    params["storagePluginId"] = json_storage_plugin_id

    params["connectionPoint"] = connection_point

    json_credentials_id = str(credentials_id)
    params["credentialsId"] = json_credentials_id

    params["port"] = port

    params["skip"] = skip

    params["limit"] = limit

    json_order_column: str | Unset = UNSET
    if not isinstance(order_column, Unset):
        json_order_column = order_column.value

    params["orderColumn"] = json_order_column

    params["orderAsc"] = order_asc

    params["nameFilter"] = name_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/storageInfrastructure/infrastructureVolumes",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | StorageInfrastructureVolumesResult | None:
    if response.status_code == 200:
        response_200 = StorageInfrastructureVolumesResult.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | StorageInfrastructureVolumesResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    storage_plugin_id: UUID,
    connection_point: str,
    credentials_id: UUID,
    port: int,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EStorageInfrastructureVolumeFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | StorageInfrastructureVolumesResult]:
    """Get Infrastructure Volumes by Connection Settings

     The HTTP GET request to the `/api/v1/storageInfrastructure/infrastructureVolumes` endpoint connects
    to a storage system with the specified connection settings and gets an array of volumes available on
    the storage system. The storage system does not need to be added to the backup infrastructure. The
    request is supported only for storage systems that work through storage plug-ins.<p>**Available
    to**&#58; Backup Administrator.</p>

    Args:
        storage_plugin_id (UUID):
        connection_point (str):
        credentials_id (UUID):
        port (int):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EStorageInfrastructureVolumeFiltersOrderColumn | Unset): Sorts
            infrastructure volumes by one of the volume parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StorageInfrastructureVolumesResult]
    """

    kwargs = _get_kwargs(
        storage_plugin_id=storage_plugin_id,
        connection_point=connection_point,
        credentials_id=credentials_id,
        port=port,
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
    *,
    client: AuthenticatedClient | Client,
    storage_plugin_id: UUID,
    connection_point: str,
    credentials_id: UUID,
    port: int,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EStorageInfrastructureVolumeFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | StorageInfrastructureVolumesResult | None:
    """Get Infrastructure Volumes by Connection Settings

     The HTTP GET request to the `/api/v1/storageInfrastructure/infrastructureVolumes` endpoint connects
    to a storage system with the specified connection settings and gets an array of volumes available on
    the storage system. The storage system does not need to be added to the backup infrastructure. The
    request is supported only for storage systems that work through storage plug-ins.<p>**Available
    to**&#58; Backup Administrator.</p>

    Args:
        storage_plugin_id (UUID):
        connection_point (str):
        credentials_id (UUID):
        port (int):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EStorageInfrastructureVolumeFiltersOrderColumn | Unset): Sorts
            infrastructure volumes by one of the volume parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StorageInfrastructureVolumesResult
    """

    return sync_detailed(
        client=client,
        storage_plugin_id=storage_plugin_id,
        connection_point=connection_point,
        credentials_id=credentials_id,
        port=port,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    storage_plugin_id: UUID,
    connection_point: str,
    credentials_id: UUID,
    port: int,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EStorageInfrastructureVolumeFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | StorageInfrastructureVolumesResult]:
    """Get Infrastructure Volumes by Connection Settings

     The HTTP GET request to the `/api/v1/storageInfrastructure/infrastructureVolumes` endpoint connects
    to a storage system with the specified connection settings and gets an array of volumes available on
    the storage system. The storage system does not need to be added to the backup infrastructure. The
    request is supported only for storage systems that work through storage plug-ins.<p>**Available
    to**&#58; Backup Administrator.</p>

    Args:
        storage_plugin_id (UUID):
        connection_point (str):
        credentials_id (UUID):
        port (int):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EStorageInfrastructureVolumeFiltersOrderColumn | Unset): Sorts
            infrastructure volumes by one of the volume parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StorageInfrastructureVolumesResult]
    """

    kwargs = _get_kwargs(
        storage_plugin_id=storage_plugin_id,
        connection_point=connection_point,
        credentials_id=credentials_id,
        port=port,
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
    *,
    client: AuthenticatedClient | Client,
    storage_plugin_id: UUID,
    connection_point: str,
    credentials_id: UUID,
    port: int,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EStorageInfrastructureVolumeFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | StorageInfrastructureVolumesResult | None:
    """Get Infrastructure Volumes by Connection Settings

     The HTTP GET request to the `/api/v1/storageInfrastructure/infrastructureVolumes` endpoint connects
    to a storage system with the specified connection settings and gets an array of volumes available on
    the storage system. The storage system does not need to be added to the backup infrastructure. The
    request is supported only for storage systems that work through storage plug-ins.<p>**Available
    to**&#58; Backup Administrator.</p>

    Args:
        storage_plugin_id (UUID):
        connection_point (str):
        credentials_id (UUID):
        port (int):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EStorageInfrastructureVolumeFiltersOrderColumn | Unset): Sorts
            infrastructure volumes by one of the volume parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StorageInfrastructureVolumesResult
    """

    return (
        await asyncio_detailed(
            client=client,
            storage_plugin_id=storage_plugin_id,
            connection_point=connection_point,
            credentials_id=credentials_id,
            port=port,
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            x_api_version=x_api_version,
        )
    ).parsed
