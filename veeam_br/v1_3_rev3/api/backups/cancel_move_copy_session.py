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
    session_id: UUID,
    *,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/backups/moveCopySessions/{session_id}/cancel".format(
            session_id=quote(str(session_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SessionModel | None:
    if response.status_code == 200:
        response_200 = SessionModel.from_dict(response.json())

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
) -> Response[Error | SessionModel]:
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
) -> Response[Error | SessionModel]:
    """Cancel Moving or Copying Backups

     The HTTP POST request to the `/api/v1/backups/moveCopySessions/{sessionId}/cancel` endpoint cancels
    a starting or running session that moves or copies backups. Veeam Backup & Replication stops the
    session and automatically starts a session that undoes the changes; the canceled session gets the
    Failed result. The following exceptions apply:<ul><li>If the request arrives when Veeam Backup &
    Replication is already finalizing the moved or copied backups, the cancel does not take effect and
    the session can complete successfully. Check the session `result` after the session
    stops.</li><li>If the session performs the `Retry`, `ForgetFailed` or `StopAndUndo` action, Veeam
    Backup & Replication does not start the undo, and the session switches to the `ActionRequired`
    state. To complete the operation, run the [Manage Session of Moving or Copying Backups Awaiting
    Action](Backups#operation/ManageMoveCopySession) request.</li></ul><p>**Available to**&#58; Backup
    Administrator. Also available to custom roles that have backup permissions.</p>

    Args:
        session_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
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
) -> Error | SessionModel | None:
    """Cancel Moving or Copying Backups

     The HTTP POST request to the `/api/v1/backups/moveCopySessions/{sessionId}/cancel` endpoint cancels
    a starting or running session that moves or copies backups. Veeam Backup & Replication stops the
    session and automatically starts a session that undoes the changes; the canceled session gets the
    Failed result. The following exceptions apply:<ul><li>If the request arrives when Veeam Backup &
    Replication is already finalizing the moved or copied backups, the cancel does not take effect and
    the session can complete successfully. Check the session `result` after the session
    stops.</li><li>If the session performs the `Retry`, `ForgetFailed` or `StopAndUndo` action, Veeam
    Backup & Replication does not start the undo, and the session switches to the `ActionRequired`
    state. To complete the operation, run the [Manage Session of Moving or Copying Backups Awaiting
    Action](Backups#operation/ManageMoveCopySession) request.</li></ul><p>**Available to**&#58; Backup
    Administrator. Also available to custom roles that have backup permissions.</p>

    Args:
        session_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SessionModel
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
) -> Response[Error | SessionModel]:
    """Cancel Moving or Copying Backups

     The HTTP POST request to the `/api/v1/backups/moveCopySessions/{sessionId}/cancel` endpoint cancels
    a starting or running session that moves or copies backups. Veeam Backup & Replication stops the
    session and automatically starts a session that undoes the changes; the canceled session gets the
    Failed result. The following exceptions apply:<ul><li>If the request arrives when Veeam Backup &
    Replication is already finalizing the moved or copied backups, the cancel does not take effect and
    the session can complete successfully. Check the session `result` after the session
    stops.</li><li>If the session performs the `Retry`, `ForgetFailed` or `StopAndUndo` action, Veeam
    Backup & Replication does not start the undo, and the session switches to the `ActionRequired`
    state. To complete the operation, run the [Manage Session of Moving or Copying Backups Awaiting
    Action](Backups#operation/ManageMoveCopySession) request.</li></ul><p>**Available to**&#58; Backup
    Administrator. Also available to custom roles that have backup permissions.</p>

    Args:
        session_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SessionModel]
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
) -> Error | SessionModel | None:
    """Cancel Moving or Copying Backups

     The HTTP POST request to the `/api/v1/backups/moveCopySessions/{sessionId}/cancel` endpoint cancels
    a starting or running session that moves or copies backups. Veeam Backup & Replication stops the
    session and automatically starts a session that undoes the changes; the canceled session gets the
    Failed result. The following exceptions apply:<ul><li>If the request arrives when Veeam Backup &
    Replication is already finalizing the moved or copied backups, the cancel does not take effect and
    the session can complete successfully. Check the session `result` after the session
    stops.</li><li>If the session performs the `Retry`, `ForgetFailed` or `StopAndUndo` action, Veeam
    Backup & Replication does not start the undo, and the session switches to the `ActionRequired`
    state. To complete the operation, run the [Manage Session of Moving or Copying Backups Awaiting
    Action](Backups#operation/ManageMoveCopySession) request.</li></ul><p>**Available to**&#58; Backup
    Administrator. Also available to custom roles that have backup permissions.</p>

    Args:
        session_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SessionModel
    """

    return (
        await asyncio_detailed(
            session_id=session_id,
            client=client,
            x_api_version=x_api_version,
        )
    ).parsed
