from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.application_backup_snapshot_session_model import (
    ApplicationBackupSnapshotSessionModel,
)
from ...models.error import Error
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
        "url": "/api/v1/backupInfrastructure/applicationBackupRepositories/{id}/snapshots".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ApplicationBackupSnapshotSessionModel | Error | None:
    if response.status_code == 201:
        response_201 = ApplicationBackupSnapshotSessionModel.from_dict(response.json())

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
) -> Response[ApplicationBackupSnapshotSessionModel | Error]:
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
) -> Response[ApplicationBackupSnapshotSessionModel | Error]:
    """Create Application Backup Repository Snapshot

     The HTTP POST request to the
    `/api/v1/backupInfrastructure/applicationBackupRepositories/{id}/snapshots` endpoint starts creating
    a snapshot of an application backup repository that has the specified `id`. The snapshot is created
    and the repository is rescanned in the background, so the request returns as soon as the operation
    has been started.<p>You can create a snapshot only if the snapshot schedule is enabled for the
    repository.</p><p>**Available to**&#58; Backup Administrator, Backup Operator. Also available to
    custom roles that have backup permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationBackupSnapshotSessionModel | Error]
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
) -> ApplicationBackupSnapshotSessionModel | Error | None:
    """Create Application Backup Repository Snapshot

     The HTTP POST request to the
    `/api/v1/backupInfrastructure/applicationBackupRepositories/{id}/snapshots` endpoint starts creating
    a snapshot of an application backup repository that has the specified `id`. The snapshot is created
    and the repository is rescanned in the background, so the request returns as soon as the operation
    has been started.<p>You can create a snapshot only if the snapshot schedule is enabled for the
    repository.</p><p>**Available to**&#58; Backup Administrator, Backup Operator. Also available to
    custom roles that have backup permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationBackupSnapshotSessionModel | Error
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
) -> Response[ApplicationBackupSnapshotSessionModel | Error]:
    """Create Application Backup Repository Snapshot

     The HTTP POST request to the
    `/api/v1/backupInfrastructure/applicationBackupRepositories/{id}/snapshots` endpoint starts creating
    a snapshot of an application backup repository that has the specified `id`. The snapshot is created
    and the repository is rescanned in the background, so the request returns as soon as the operation
    has been started.<p>You can create a snapshot only if the snapshot schedule is enabled for the
    repository.</p><p>**Available to**&#58; Backup Administrator, Backup Operator. Also available to
    custom roles that have backup permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationBackupSnapshotSessionModel | Error]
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
) -> ApplicationBackupSnapshotSessionModel | Error | None:
    """Create Application Backup Repository Snapshot

     The HTTP POST request to the
    `/api/v1/backupInfrastructure/applicationBackupRepositories/{id}/snapshots` endpoint starts creating
    a snapshot of an application backup repository that has the specified `id`. The snapshot is created
    and the repository is rescanned in the background, so the request returns as soon as the operation
    has been started.<p>You can create a snapshot only if the snapshot schedule is enabled for the
    repository.</p><p>**Available to**&#58; Backup Administrator, Backup Operator. Also available to
    custom roles that have backup permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationBackupSnapshotSessionModel | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            x_api_version=x_api_version,
        )
    ).parsed
