from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.pre_installed_agents_protection_group_package_spec import (
    PreInstalledAgentsProtectionGroupPackageSpec,
)
from ...models.task_model import TaskModel
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: PreInstalledAgentsProtectionGroupPackageSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/agents/protectionGroups/{id}/packages/prepareDownload".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | TaskModel | None:
    if response.status_code == 201:
        response_201 = TaskModel.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | TaskModel]:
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
    body: PreInstalledAgentsProtectionGroupPackageSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | TaskModel]:
    """Prepare Protection Group Packages Download

     The HTTP POST request to the `/api/v1/agents/protectionGroups/{id}/packages/prepareDownload`
    endpoint starts a task that prepares agent installation packages for the protection group and packs
    them into an archive. Use this request with protection groups with pre-installed backup agents.
    <p>To download the archive, specify the task ID in the [Download Prepared Protection Group
    Packages](Agents#operation/DownloadPreparedProtectionGroupPackages) request.</p><p>**Available
    to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (PreInstalledAgentsProtectionGroupPackageSpec): Package download settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TaskModel]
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
    body: PreInstalledAgentsProtectionGroupPackageSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | TaskModel | None:
    """Prepare Protection Group Packages Download

     The HTTP POST request to the `/api/v1/agents/protectionGroups/{id}/packages/prepareDownload`
    endpoint starts a task that prepares agent installation packages for the protection group and packs
    them into an archive. Use this request with protection groups with pre-installed backup agents.
    <p>To download the archive, specify the task ID in the [Download Prepared Protection Group
    Packages](Agents#operation/DownloadPreparedProtectionGroupPackages) request.</p><p>**Available
    to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (PreInstalledAgentsProtectionGroupPackageSpec): Package download settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TaskModel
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
    body: PreInstalledAgentsProtectionGroupPackageSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | TaskModel]:
    """Prepare Protection Group Packages Download

     The HTTP POST request to the `/api/v1/agents/protectionGroups/{id}/packages/prepareDownload`
    endpoint starts a task that prepares agent installation packages for the protection group and packs
    them into an archive. Use this request with protection groups with pre-installed backup agents.
    <p>To download the archive, specify the task ID in the [Download Prepared Protection Group
    Packages](Agents#operation/DownloadPreparedProtectionGroupPackages) request.</p><p>**Available
    to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (PreInstalledAgentsProtectionGroupPackageSpec): Package download settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TaskModel]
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
    body: PreInstalledAgentsProtectionGroupPackageSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | TaskModel | None:
    """Prepare Protection Group Packages Download

     The HTTP POST request to the `/api/v1/agents/protectionGroups/{id}/packages/prepareDownload`
    endpoint starts a task that prepares agent installation packages for the protection group and packs
    them into an archive. Use this request with protection groups with pre-installed backup agents.
    <p>To download the archive, specify the task ID in the [Download Prepared Protection Group
    Packages](Agents#operation/DownloadPreparedProtectionGroupPackages) request.</p><p>**Available
    to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (PreInstalledAgentsProtectionGroupPackageSpec): Package download settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TaskModel
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
