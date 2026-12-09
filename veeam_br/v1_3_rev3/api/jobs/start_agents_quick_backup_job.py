from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_quick_backup_batch_result import AgentQuickBackupBatchResult
from ...models.agent_quick_backup_spec import AgentQuickBackupSpec
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: AgentQuickBackupSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/jobs/quickBackup/agents",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentQuickBackupBatchResult | Error | None:
    if response.status_code == 201:
        response_201 = AgentQuickBackupBatchResult.from_dict(response.json())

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
) -> Response[AgentQuickBackupBatchResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AgentQuickBackupSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[AgentQuickBackupBatchResult | Error]:
    """Start Quick Backup for Agent-Managed Machines

     The HTTP POST request to the `/api/v1/jobs/quickBackup/agents` endpoint performs quick backup for
    the specified agent-managed machines.<p>Quick backup creates an incremental backup and adds a new
    restore point to the backup chain. You can perform quick backup only for machines that have been
    successfully backed up at least once and have a full restore point.</p><p>Machines that belong to
    the same parent agent backup job are processed together by a single run of that job.</p><p>If the
    state of any specified machine does not allow quick backup, the request is rejected, and none of the
    machines is processed. If a machine cannot be queued because the backup job that includes it is
    already running or because its backup chain does not allow quick backup, the request succeeds, and
    the `status` property of the machine result shows the outcome.</p><p>**Available to**&#58; Backup
    Administrator, Backup Operator. Also available to custom roles that have backup permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (AgentQuickBackupSpec): Settings for starting quick backup for multiple agent-managed
            machines.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentQuickBackupBatchResult | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: AgentQuickBackupSpec,
    x_api_version: str = "1.3-rev3",
) -> AgentQuickBackupBatchResult | Error | None:
    """Start Quick Backup for Agent-Managed Machines

     The HTTP POST request to the `/api/v1/jobs/quickBackup/agents` endpoint performs quick backup for
    the specified agent-managed machines.<p>Quick backup creates an incremental backup and adds a new
    restore point to the backup chain. You can perform quick backup only for machines that have been
    successfully backed up at least once and have a full restore point.</p><p>Machines that belong to
    the same parent agent backup job are processed together by a single run of that job.</p><p>If the
    state of any specified machine does not allow quick backup, the request is rejected, and none of the
    machines is processed. If a machine cannot be queued because the backup job that includes it is
    already running or because its backup chain does not allow quick backup, the request succeeds, and
    the `status` property of the machine result shows the outcome.</p><p>**Available to**&#58; Backup
    Administrator, Backup Operator. Also available to custom roles that have backup permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (AgentQuickBackupSpec): Settings for starting quick backup for multiple agent-managed
            machines.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentQuickBackupBatchResult | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: AgentQuickBackupSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[AgentQuickBackupBatchResult | Error]:
    """Start Quick Backup for Agent-Managed Machines

     The HTTP POST request to the `/api/v1/jobs/quickBackup/agents` endpoint performs quick backup for
    the specified agent-managed machines.<p>Quick backup creates an incremental backup and adds a new
    restore point to the backup chain. You can perform quick backup only for machines that have been
    successfully backed up at least once and have a full restore point.</p><p>Machines that belong to
    the same parent agent backup job are processed together by a single run of that job.</p><p>If the
    state of any specified machine does not allow quick backup, the request is rejected, and none of the
    machines is processed. If a machine cannot be queued because the backup job that includes it is
    already running or because its backup chain does not allow quick backup, the request succeeds, and
    the `status` property of the machine result shows the outcome.</p><p>**Available to**&#58; Backup
    Administrator, Backup Operator. Also available to custom roles that have backup permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (AgentQuickBackupSpec): Settings for starting quick backup for multiple agent-managed
            machines.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentQuickBackupBatchResult | Error]
    """

    kwargs = _get_kwargs(
        body=body,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: AgentQuickBackupSpec,
    x_api_version: str = "1.3-rev3",
) -> AgentQuickBackupBatchResult | Error | None:
    """Start Quick Backup for Agent-Managed Machines

     The HTTP POST request to the `/api/v1/jobs/quickBackup/agents` endpoint performs quick backup for
    the specified agent-managed machines.<p>Quick backup creates an incremental backup and adds a new
    restore point to the backup chain. You can perform quick backup only for machines that have been
    successfully backed up at least once and have a full restore point.</p><p>Machines that belong to
    the same parent agent backup job are processed together by a single run of that job.</p><p>If the
    state of any specified machine does not allow quick backup, the request is rejected, and none of the
    machines is processed. If a machine cannot be queued because the backup job that includes it is
    already running or because its backup chain does not allow quick backup, the request succeeds, and
    the `status` property of the machine result shows the outcome.</p><p>**Available to**&#58; Backup
    Administrator, Backup Operator. Also available to custom roles that have backup permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (AgentQuickBackupSpec): Settings for starting quick backup for multiple agent-managed
            machines.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentQuickBackupBatchResult | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
