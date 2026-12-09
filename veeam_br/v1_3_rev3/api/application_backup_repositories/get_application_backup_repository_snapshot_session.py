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
    session_id: UUID,
    *,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/backupInfrastructure/applicationBackupRepositories/snapshotSessions/{session_id}".format(
            session_id=quote(str(session_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ApplicationBackupSnapshotSessionModel | Error | None:
    if response.status_code == 200:
        response_200 = ApplicationBackupSnapshotSessionModel.from_dict(response.json())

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
) -> Response[ApplicationBackupSnapshotSessionModel | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> Response[ApplicationBackupSnapshotSessionModel | Error]:
    """Get Snapshot Session

     The HTTP GET request to the
    `/api/v1/backupInfrastructure/applicationBackupRepositories/snapshotSessions/{sessionId}` endpoint
    gets a snapshot session that has the specified `sessionId`. Use this request to track a session
    started by the [Create Application Backup Repository Snapshot](Application-Backup-
    Repositories#operation/CreateApplicationBackupRepositorySnapshot) request.<p>Sessions are kept for 7
    days after they start, then they are removed. Sessions are also removed when the Veeam Backup
    Service restarts.</p><p>**Available to**&#58; Backup Administrator, Backup Operator, Restore
    Operator, Backup Viewer, Security Administrator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        session_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationBackupSnapshotSessionModel | Error]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> ApplicationBackupSnapshotSessionModel | Error | None:
    """Get Snapshot Session

     The HTTP GET request to the
    `/api/v1/backupInfrastructure/applicationBackupRepositories/snapshotSessions/{sessionId}` endpoint
    gets a snapshot session that has the specified `sessionId`. Use this request to track a session
    started by the [Create Application Backup Repository Snapshot](Application-Backup-
    Repositories#operation/CreateApplicationBackupRepositorySnapshot) request.<p>Sessions are kept for 7
    days after they start, then they are removed. Sessions are also removed when the Veeam Backup
    Service restarts.</p><p>**Available to**&#58; Backup Administrator, Backup Operator, Restore
    Operator, Backup Viewer, Security Administrator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        session_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationBackupSnapshotSessionModel | Error
    """

    return sync_detailed(
        session_id=session_id,
        client=client,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> Response[ApplicationBackupSnapshotSessionModel | Error]:
    """Get Snapshot Session

     The HTTP GET request to the
    `/api/v1/backupInfrastructure/applicationBackupRepositories/snapshotSessions/{sessionId}` endpoint
    gets a snapshot session that has the specified `sessionId`. Use this request to track a session
    started by the [Create Application Backup Repository Snapshot](Application-Backup-
    Repositories#operation/CreateApplicationBackupRepositorySnapshot) request.<p>Sessions are kept for 7
    days after they start, then they are removed. Sessions are also removed when the Veeam Backup
    Service restarts.</p><p>**Available to**&#58; Backup Administrator, Backup Operator, Restore
    Operator, Backup Viewer, Security Administrator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        session_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationBackupSnapshotSessionModel | Error]
    """

    kwargs = _get_kwargs(
        session_id=session_id,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    session_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> ApplicationBackupSnapshotSessionModel | Error | None:
    """Get Snapshot Session

     The HTTP GET request to the
    `/api/v1/backupInfrastructure/applicationBackupRepositories/snapshotSessions/{sessionId}` endpoint
    gets a snapshot session that has the specified `sessionId`. Use this request to track a session
    started by the [Create Application Backup Repository Snapshot](Application-Backup-
    Repositories#operation/CreateApplicationBackupRepositorySnapshot) request.<p>Sessions are kept for 7
    days after they start, then they are removed. Sessions are also removed when the Veeam Backup
    Service restarts.</p><p>**Available to**&#58; Backup Administrator, Backup Operator, Restore
    Operator, Backup Viewer, Security Administrator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        session_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationBackupSnapshotSessionModel | Error
    """

    return (
        await asyncio_detailed(
            session_id=session_id,
            client=client,
            x_api_version=x_api_version,
        )
    ).parsed
