from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.session_model import SessionModel
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/backupInfrastructure/externalRepositories/{id}/upgrade".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SessionModel | None:
    if response.status_code == 201:
        response_201 = SessionModel.from_dict(response.json())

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
) -> Response[Error | SessionModel]:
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
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Upgrade External Repository

     The HTTP POST request to the `/api/v1/backupInfrastructure/externalRepositories/{id}/upgrade`
    endpoint upgrades the components on the servers that serve an out-of-date external repository that
    has the specified `id`&#58; its host, mount servers and gateway servers. Servers shared with other
    repositories are upgraded as well. If the components are already up to date, the request fails. The
    Veeam plug-in that serves the repository (Veeam Plug-in for AWS, Veeam Plug-in for Microsoft Azure
    or Veeam Plug-in for Google Cloud) must be installed on the backup server.<p>The request creates a
    `HostComponentsUpdate` session.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
    """

    kwargs = _get_kwargs(
        id=id,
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
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Upgrade External Repository

     The HTTP POST request to the `/api/v1/backupInfrastructure/externalRepositories/{id}/upgrade`
    endpoint upgrades the components on the servers that serve an out-of-date external repository that
    has the specified `id`&#58; its host, mount servers and gateway servers. Servers shared with other
    repositories are upgraded as well. If the components are already up to date, the request fails. The
    Veeam plug-in that serves the repository (Veeam Plug-in for AWS, Veeam Plug-in for Microsoft Azure
    or Veeam Plug-in for Google Cloud) must be installed on the backup server.<p>The request creates a
    `HostComponentsUpdate` session.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SessionModel
    """

    return sync_detailed(
        id=id,
        client=client,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SessionModel]:
    """Upgrade External Repository

     The HTTP POST request to the `/api/v1/backupInfrastructure/externalRepositories/{id}/upgrade`
    endpoint upgrades the components on the servers that serve an out-of-date external repository that
    has the specified `id`&#58; its host, mount servers and gateway servers. Servers shared with other
    repositories are upgraded as well. If the components are already up to date, the request fails. The
    Veeam plug-in that serves the repository (Veeam Plug-in for AWS, Veeam Plug-in for Microsoft Azure
    or Veeam Plug-in for Google Cloud) must be installed on the backup server.<p>The request creates a
    `HostComponentsUpdate` session.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
    """

    kwargs = _get_kwargs(
        id=id,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> Error | SessionModel | None:
    """Upgrade External Repository

     The HTTP POST request to the `/api/v1/backupInfrastructure/externalRepositories/{id}/upgrade`
    endpoint upgrades the components on the servers that serve an out-of-date external repository that
    has the specified `id`&#58; its host, mount servers and gateway servers. Servers shared with other
    repositories are upgraded as well. If the components are already up to date, the request fails. The
    Veeam plug-in that serves the repository (Veeam Plug-in for AWS, Veeam Plug-in for Microsoft Azure
    or Veeam Plug-in for Google Cloud) must be installed on the backup server.<p>The request creates a
    `HostComponentsUpdate` session.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SessionModel
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            x_api_version=x_api_version,
        )
    ).parsed
