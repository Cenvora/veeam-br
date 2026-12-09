from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_recovery_appliance_driver_upload_session_model import (
    AgentRecoveryApplianceDriverUploadSessionModel,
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
        "url": "/api/v1/agents/recoveryAppliances/{id}/drivers/keepAlive".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentRecoveryApplianceDriverUploadSessionModel | Error | None:
    if response.status_code == 200:
        response_200 = AgentRecoveryApplianceDriverUploadSessionModel.from_dict(
            response.json()
        )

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
) -> Response[AgentRecoveryApplianceDriverUploadSessionModel | Error]:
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
) -> Response[AgentRecoveryApplianceDriverUploadSessionModel | Error]:
    """Keep Alive Agent Recovery Appliance Driver Upload Session

     The HTTP POST request to the `/api/v1/agents/recoveryAppliances/{id}/drivers/keepAlive` endpoint
    keeps the driver package upload session alive for the agent recovery appliance that has the
    specified `id`. If the `isAlive` property in the response is `false`, the session has already been
    removed or has expired, and you must upload the package again.<p>**Available to**&#58; Backup
    Administrator, Restore Operator. Also available to custom roles that have restore permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRecoveryApplianceDriverUploadSessionModel | Error]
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
) -> AgentRecoveryApplianceDriverUploadSessionModel | Error | None:
    """Keep Alive Agent Recovery Appliance Driver Upload Session

     The HTTP POST request to the `/api/v1/agents/recoveryAppliances/{id}/drivers/keepAlive` endpoint
    keeps the driver package upload session alive for the agent recovery appliance that has the
    specified `id`. If the `isAlive` property in the response is `false`, the session has already been
    removed or has expired, and you must upload the package again.<p>**Available to**&#58; Backup
    Administrator, Restore Operator. Also available to custom roles that have restore permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRecoveryApplianceDriverUploadSessionModel | Error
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
) -> Response[AgentRecoveryApplianceDriverUploadSessionModel | Error]:
    """Keep Alive Agent Recovery Appliance Driver Upload Session

     The HTTP POST request to the `/api/v1/agents/recoveryAppliances/{id}/drivers/keepAlive` endpoint
    keeps the driver package upload session alive for the agent recovery appliance that has the
    specified `id`. If the `isAlive` property in the response is `false`, the session has already been
    removed or has expired, and you must upload the package again.<p>**Available to**&#58; Backup
    Administrator, Restore Operator. Also available to custom roles that have restore permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRecoveryApplianceDriverUploadSessionModel | Error]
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
) -> AgentRecoveryApplianceDriverUploadSessionModel | Error | None:
    """Keep Alive Agent Recovery Appliance Driver Upload Session

     The HTTP POST request to the `/api/v1/agents/recoveryAppliances/{id}/drivers/keepAlive` endpoint
    keeps the driver package upload session alive for the agent recovery appliance that has the
    specified `id`. If the `isAlive` property in the response is `false`, the session has already been
    removed or has expired, and you must upload the package again.<p>**Available to**&#58; Backup
    Administrator, Restore Operator. Also available to custom roles that have restore permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRecoveryApplianceDriverUploadSessionModel | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            x_api_version=x_api_version,
        )
    ).parsed
