from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.restore_layout import RestoreLayout
from ...types import Response


def _get_kwargs(
    disk_management_session_id: UUID,
    *,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/diskManagement/{disk_management_session_id}/refreshLayout".format(
            disk_management_session_id=quote(str(disk_management_session_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | RestoreLayout | None:
    if response.status_code == 200:
        response_200 = RestoreLayout.from_dict(response.json())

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
) -> Response[Error | RestoreLayout]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    disk_management_session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | RestoreLayout]:
    """Refresh Restore Layout of Host

     The HTTP PUT request to the `/api/v1/diskManagement/{diskManagementSessionId}/refreshLayout`
    endpoint re-reads the disk layout of the host, maps the backup layout to it again and returns the
    refreshed restore layout. Run this request to detect disks that became visible to the host after the
    disk management session started, for example, after you installed a storage controller driver. The
    request discards manual mapping changes made in the session.<p>**Available to**&#58; Backup
    Administrator, Restore Operator. Also available to custom roles that have restore permissions.</p>

    Args:
        disk_management_session_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RestoreLayout]
    """

    kwargs = _get_kwargs(
        disk_management_session_id=disk_management_session_id,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    disk_management_session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> Error | RestoreLayout | None:
    """Refresh Restore Layout of Host

     The HTTP PUT request to the `/api/v1/diskManagement/{diskManagementSessionId}/refreshLayout`
    endpoint re-reads the disk layout of the host, maps the backup layout to it again and returns the
    refreshed restore layout. Run this request to detect disks that became visible to the host after the
    disk management session started, for example, after you installed a storage controller driver. The
    request discards manual mapping changes made in the session.<p>**Available to**&#58; Backup
    Administrator, Restore Operator. Also available to custom roles that have restore permissions.</p>

    Args:
        disk_management_session_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RestoreLayout
    """

    return sync_detailed(
        disk_management_session_id=disk_management_session_id,
        client=client,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    disk_management_session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | RestoreLayout]:
    """Refresh Restore Layout of Host

     The HTTP PUT request to the `/api/v1/diskManagement/{diskManagementSessionId}/refreshLayout`
    endpoint re-reads the disk layout of the host, maps the backup layout to it again and returns the
    refreshed restore layout. Run this request to detect disks that became visible to the host after the
    disk management session started, for example, after you installed a storage controller driver. The
    request discards manual mapping changes made in the session.<p>**Available to**&#58; Backup
    Administrator, Restore Operator. Also available to custom roles that have restore permissions.</p>

    Args:
        disk_management_session_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | RestoreLayout]
    """

    kwargs = _get_kwargs(
        disk_management_session_id=disk_management_session_id,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    disk_management_session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> Error | RestoreLayout | None:
    """Refresh Restore Layout of Host

     The HTTP PUT request to the `/api/v1/diskManagement/{diskManagementSessionId}/refreshLayout`
    endpoint re-reads the disk layout of the host, maps the backup layout to it again and returns the
    refreshed restore layout. Run this request to detect disks that became visible to the host after the
    disk management session started, for example, after you installed a storage controller driver. The
    request discards manual mapping changes made in the session.<p>**Available to**&#58; Backup
    Administrator, Restore Operator. Also available to custom roles that have restore permissions.</p>

    Args:
        disk_management_session_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | RestoreLayout
    """

    return (
        await asyncio_detailed(
            disk_management_session_id=disk_management_session_id,
            client=client,
            x_api_version=x_api_version,
        )
    ).parsed
