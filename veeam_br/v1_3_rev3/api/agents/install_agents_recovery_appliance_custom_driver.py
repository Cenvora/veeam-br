from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_recovery_appliance_devices_result import (
    AgentRecoveryApplianceDevicesResult,
)
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
    upload_id: UUID,
    *,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/agents/recoveryAppliances/{id}/drivers/{upload_id}/install".format(
            id=quote(str(id), safe=""),
            upload_id=quote(str(upload_id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentRecoveryApplianceDevicesResult | Error | None:
    if response.status_code == 200:
        response_200 = AgentRecoveryApplianceDevicesResult.from_dict(response.json())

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

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())

        return response_410

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AgentRecoveryApplianceDevicesResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    upload_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> Response[AgentRecoveryApplianceDevicesResult | Error]:
    """Install Custom Driver on Agent Recovery Appliance

     The HTTP POST request to the `/api/v1/agents/recoveryAppliances/{id}/drivers/{uploadId}/install`
    endpoint installs a custom driver package that you uploaded to the backup server on the agent
    recovery appliance that has the specified `id`. The `uploadId` identifies the uploaded driver
    package. If the installation succeeds, the response contains the refreshed list of devices of the
    agent recovery appliance with their driver statuses after the installation.<p>**Available to**&#58;
    Backup Administrator, Restore Operator. Also available to custom roles that have restore
    permissions.</p>

    Args:
        id (UUID):
        upload_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRecoveryApplianceDevicesResult | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        upload_id=upload_id,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    upload_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> AgentRecoveryApplianceDevicesResult | Error | None:
    """Install Custom Driver on Agent Recovery Appliance

     The HTTP POST request to the `/api/v1/agents/recoveryAppliances/{id}/drivers/{uploadId}/install`
    endpoint installs a custom driver package that you uploaded to the backup server on the agent
    recovery appliance that has the specified `id`. The `uploadId` identifies the uploaded driver
    package. If the installation succeeds, the response contains the refreshed list of devices of the
    agent recovery appliance with their driver statuses after the installation.<p>**Available to**&#58;
    Backup Administrator, Restore Operator. Also available to custom roles that have restore
    permissions.</p>

    Args:
        id (UUID):
        upload_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRecoveryApplianceDevicesResult | Error
    """

    return sync_detailed(
        id=id,
        upload_id=upload_id,
        client=client,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    upload_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> Response[AgentRecoveryApplianceDevicesResult | Error]:
    """Install Custom Driver on Agent Recovery Appliance

     The HTTP POST request to the `/api/v1/agents/recoveryAppliances/{id}/drivers/{uploadId}/install`
    endpoint installs a custom driver package that you uploaded to the backup server on the agent
    recovery appliance that has the specified `id`. The `uploadId` identifies the uploaded driver
    package. If the installation succeeds, the response contains the refreshed list of devices of the
    agent recovery appliance with their driver statuses after the installation.<p>**Available to**&#58;
    Backup Administrator, Restore Operator. Also available to custom roles that have restore
    permissions.</p>

    Args:
        id (UUID):
        upload_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRecoveryApplianceDevicesResult | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        upload_id=upload_id,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    upload_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> AgentRecoveryApplianceDevicesResult | Error | None:
    """Install Custom Driver on Agent Recovery Appliance

     The HTTP POST request to the `/api/v1/agents/recoveryAppliances/{id}/drivers/{uploadId}/install`
    endpoint installs a custom driver package that you uploaded to the backup server on the agent
    recovery appliance that has the specified `id`. The `uploadId` identifies the uploaded driver
    package. If the installation succeeds, the response contains the refreshed list of devices of the
    agent recovery appliance with their driver statuses after the installation.<p>**Available to**&#58;
    Backup Administrator, Restore Operator. Also available to custom roles that have restore
    permissions.</p>

    Args:
        id (UUID):
        upload_id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRecoveryApplianceDevicesResult | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            upload_id=upload_id,
            client=client,
            x_api_version=x_api_version,
        )
    ).parsed
