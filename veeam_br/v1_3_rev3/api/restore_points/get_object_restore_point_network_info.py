from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.flexible_filters import FlexibleFilters
from ...models.object_restore_point_network_info_result import (
    ObjectRestorePointNetworkInfoResult,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    body: FlexibleFilters | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/restorePoints/{id}/networkInfo".format(
            id=quote(str(id), safe=""),
        ),
    }

    if not isinstance(body, Unset):
        _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ObjectRestorePointNetworkInfoResult | None:
    if response.status_code == 200:
        response_200 = ObjectRestorePointNetworkInfoResult.from_dict(response.json())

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
) -> Response[Error | ObjectRestorePointNetworkInfoResult]:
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
    body: FlexibleFilters | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ObjectRestorePointNetworkInfoResult]:
    """Get Restore Point Network Info

     The HTTP POST request to the `/api/v1/restorePoints/{id}/networkInfo` path allows you to get an
    array of network interfaces from a restore point that has the specified `id`.<p>**Available
    to**&#58; Backup Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to
    custom roles that have backup or restore permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (FlexibleFilters | Unset): Pagination, filtering and sorting settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ObjectRestorePointNetworkInfoResult]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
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
    body: FlexibleFilters | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | ObjectRestorePointNetworkInfoResult | None:
    """Get Restore Point Network Info

     The HTTP POST request to the `/api/v1/restorePoints/{id}/networkInfo` path allows you to get an
    array of network interfaces from a restore point that has the specified `id`.<p>**Available
    to**&#58; Backup Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to
    custom roles that have backup or restore permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (FlexibleFilters | Unset): Pagination, filtering and sorting settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ObjectRestorePointNetworkInfoResult
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: FlexibleFilters | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ObjectRestorePointNetworkInfoResult]:
    """Get Restore Point Network Info

     The HTTP POST request to the `/api/v1/restorePoints/{id}/networkInfo` path allows you to get an
    array of network interfaces from a restore point that has the specified `id`.<p>**Available
    to**&#58; Backup Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to
    custom roles that have backup or restore permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (FlexibleFilters | Unset): Pagination, filtering and sorting settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ObjectRestorePointNetworkInfoResult]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: FlexibleFilters | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | ObjectRestorePointNetworkInfoResult | None:
    """Get Restore Point Network Info

     The HTTP POST request to the `/api/v1/restorePoints/{id}/networkInfo` path allows you to get an
    array of network interfaces from a restore point that has the specified `id`.<p>**Available
    to**&#58; Backup Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to
    custom roles that have backup or restore permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (FlexibleFilters | Unset): Pagination, filtering and sorting settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ObjectRestorePointNetworkInfoResult
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
