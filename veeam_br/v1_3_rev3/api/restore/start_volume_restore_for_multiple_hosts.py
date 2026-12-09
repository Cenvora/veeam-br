from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.start_volume_restore_for_multiple_hosts_request import (
    StartVolumeRestoreForMultipleHostsRequest,
)
from ...models.start_volume_restore_for_multiple_hosts_result import (
    StartVolumeRestoreForMultipleHostsResult,
)
from ...types import Response


def _get_kwargs(
    *,
    body: StartVolumeRestoreForMultipleHostsRequest,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/restore/startVolumeRestoreForMultipleHosts",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | StartVolumeRestoreForMultipleHostsResult | None:
    if response.status_code == 201:
        response_201 = StartVolumeRestoreForMultipleHostsResult.from_dict(
            response.json()
        )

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
) -> Response[Error | StartVolumeRestoreForMultipleHostsResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: StartVolumeRestoreForMultipleHostsRequest,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | StartVolumeRestoreForMultipleHostsResult]:
    """Start Volume Restore for Multiple Hosts

     The HTTP POST request to the `/api/v1/restore/startVolumeRestoreForMultipleHosts` endpoint starts
    volume restore for multiple hosts in one session. The hosts must be agent recovery appliances, and
    the license installed on the backup server must allow remote bare metal recovery. Veeam Backup &
    Replication validates each host separately: the hosts that pass validation are restored in the
    returned session, and the rejected hosts are listed in the `hostErrors` array. If you specify
    several hosts and all of them are rejected, the response does not contain `session` and lists all
    hosts in `hostErrors`. If you specify one host and it is rejected, the request fails with the error
    of that host.<p>**Available to**&#58; Backup Administrator, Restore Operator. Also available to
    custom roles that have restore permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (StartVolumeRestoreForMultipleHostsRequest): Settings for starting a volume restore
            for multiple hosts in one session.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StartVolumeRestoreForMultipleHostsResult]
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
    body: StartVolumeRestoreForMultipleHostsRequest,
    x_api_version: str = "1.3-rev3",
) -> Error | StartVolumeRestoreForMultipleHostsResult | None:
    """Start Volume Restore for Multiple Hosts

     The HTTP POST request to the `/api/v1/restore/startVolumeRestoreForMultipleHosts` endpoint starts
    volume restore for multiple hosts in one session. The hosts must be agent recovery appliances, and
    the license installed on the backup server must allow remote bare metal recovery. Veeam Backup &
    Replication validates each host separately: the hosts that pass validation are restored in the
    returned session, and the rejected hosts are listed in the `hostErrors` array. If you specify
    several hosts and all of them are rejected, the response does not contain `session` and lists all
    hosts in `hostErrors`. If you specify one host and it is rejected, the request fails with the error
    of that host.<p>**Available to**&#58; Backup Administrator, Restore Operator. Also available to
    custom roles that have restore permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (StartVolumeRestoreForMultipleHostsRequest): Settings for starting a volume restore
            for multiple hosts in one session.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StartVolumeRestoreForMultipleHostsResult
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: StartVolumeRestoreForMultipleHostsRequest,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | StartVolumeRestoreForMultipleHostsResult]:
    """Start Volume Restore for Multiple Hosts

     The HTTP POST request to the `/api/v1/restore/startVolumeRestoreForMultipleHosts` endpoint starts
    volume restore for multiple hosts in one session. The hosts must be agent recovery appliances, and
    the license installed on the backup server must allow remote bare metal recovery. Veeam Backup &
    Replication validates each host separately: the hosts that pass validation are restored in the
    returned session, and the rejected hosts are listed in the `hostErrors` array. If you specify
    several hosts and all of them are rejected, the response does not contain `session` and lists all
    hosts in `hostErrors`. If you specify one host and it is rejected, the request fails with the error
    of that host.<p>**Available to**&#58; Backup Administrator, Restore Operator. Also available to
    custom roles that have restore permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (StartVolumeRestoreForMultipleHostsRequest): Settings for starting a volume restore
            for multiple hosts in one session.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | StartVolumeRestoreForMultipleHostsResult]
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
    body: StartVolumeRestoreForMultipleHostsRequest,
    x_api_version: str = "1.3-rev3",
) -> Error | StartVolumeRestoreForMultipleHostsResult | None:
    """Start Volume Restore for Multiple Hosts

     The HTTP POST request to the `/api/v1/restore/startVolumeRestoreForMultipleHosts` endpoint starts
    volume restore for multiple hosts in one session. The hosts must be agent recovery appliances, and
    the license installed on the backup server must allow remote bare metal recovery. Veeam Backup &
    Replication validates each host separately: the hosts that pass validation are restored in the
    returned session, and the rejected hosts are listed in the `hostErrors` array. If you specify
    several hosts and all of them are rejected, the response does not contain `session` and lists all
    hosts in `hostErrors`. If you specify one host and it is rejected, the request fails with the error
    of that host.<p>**Available to**&#58; Backup Administrator, Restore Operator. Also available to
    custom roles that have restore permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (StartVolumeRestoreForMultipleHostsRequest): Settings for starting a volume restore
            for multiple hosts in one session.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | StartVolumeRestoreForMultipleHostsResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
