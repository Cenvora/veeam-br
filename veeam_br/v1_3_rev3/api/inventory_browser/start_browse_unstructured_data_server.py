from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.e_inventory_permission_scope import EInventoryPermissionScope
from ...models.error import Error
from ...models.unstructured_data_inventory_browse_session_model import (
    UnstructuredDataInventoryBrowseSessionModel,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    timeout: int | Unset = UNSET,
    permission_scope: EInventoryPermissionScope | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["timeout"] = timeout

    json_permission_scope: str | Unset = UNSET
    if not isinstance(permission_scope, Unset):
        json_permission_scope = permission_scope.value

    params["permissionScope"] = json_permission_scope

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/inventory/unstructuredDataServers/{id}/startBrowse".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | UnstructuredDataInventoryBrowseSessionModel | None:
    if response.status_code == 201:
        response_201 = UnstructuredDataInventoryBrowseSessionModel.from_dict(
            response.json()
        )

        return response_201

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
) -> Response[Error | UnstructuredDataInventoryBrowseSessionModel]:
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
    timeout: int | Unset = UNSET,
    permission_scope: EInventoryPermissionScope | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | UnstructuredDataInventoryBrowseSessionModel]:
    """Start Browsing Unstructured Data Server

     The HTTP POST request to the `/api/v1/inventory/unstructuredDataServers/{id}/startBrowse` endpoint
    starts browsing an unstructured data server added to the inventory.<p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to custom roles that
    have backup or restore permissions.</p>

    Args:
        id (UUID):
        timeout (int | Unset):
        permission_scope (EInventoryPermissionScope | Unset): Inventory permission scope.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UnstructuredDataInventoryBrowseSessionModel]
    """

    kwargs = _get_kwargs(
        id=id,
        timeout=timeout,
        permission_scope=permission_scope,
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
    timeout: int | Unset = UNSET,
    permission_scope: EInventoryPermissionScope | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | UnstructuredDataInventoryBrowseSessionModel | None:
    """Start Browsing Unstructured Data Server

     The HTTP POST request to the `/api/v1/inventory/unstructuredDataServers/{id}/startBrowse` endpoint
    starts browsing an unstructured data server added to the inventory.<p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to custom roles that
    have backup or restore permissions.</p>

    Args:
        id (UUID):
        timeout (int | Unset):
        permission_scope (EInventoryPermissionScope | Unset): Inventory permission scope.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UnstructuredDataInventoryBrowseSessionModel
    """

    return sync_detailed(
        id=id,
        client=client,
        timeout=timeout,
        permission_scope=permission_scope,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    timeout: int | Unset = UNSET,
    permission_scope: EInventoryPermissionScope | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | UnstructuredDataInventoryBrowseSessionModel]:
    """Start Browsing Unstructured Data Server

     The HTTP POST request to the `/api/v1/inventory/unstructuredDataServers/{id}/startBrowse` endpoint
    starts browsing an unstructured data server added to the inventory.<p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to custom roles that
    have backup or restore permissions.</p>

    Args:
        id (UUID):
        timeout (int | Unset):
        permission_scope (EInventoryPermissionScope | Unset): Inventory permission scope.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | UnstructuredDataInventoryBrowseSessionModel]
    """

    kwargs = _get_kwargs(
        id=id,
        timeout=timeout,
        permission_scope=permission_scope,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    timeout: int | Unset = UNSET,
    permission_scope: EInventoryPermissionScope | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | UnstructuredDataInventoryBrowseSessionModel | None:
    """Start Browsing Unstructured Data Server

     The HTTP POST request to the `/api/v1/inventory/unstructuredDataServers/{id}/startBrowse` endpoint
    starts browsing an unstructured data server added to the inventory.<p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to custom roles that
    have backup or restore permissions.</p>

    Args:
        id (UUID):
        timeout (int | Unset):
        permission_scope (EInventoryPermissionScope | Unset): Inventory permission scope.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | UnstructuredDataInventoryBrowseSessionModel
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            timeout=timeout,
            permission_scope=permission_scope,
            x_api_version=x_api_version,
        )
    ).parsed
