from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.active_directory_protecting_jobs_discovery_result import (
    ActiveDirectoryProtectingJobsDiscoveryResult,
)
from ...models.active_directory_protecting_jobs_discovery_spec import (
    ActiveDirectoryProtectingJobsDiscoverySpec,
)
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: ActiveDirectoryProtectingJobsDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/inventory/activeDirectory/discoverProtectingJobs",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ActiveDirectoryProtectingJobsDiscoveryResult | Error | None:
    if response.status_code == 200:
        response_200 = ActiveDirectoryProtectingJobsDiscoveryResult.from_dict(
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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ActiveDirectoryProtectingJobsDiscoveryResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ActiveDirectoryProtectingJobsDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> Response[ActiveDirectoryProtectingJobsDiscoveryResult | Error]:
    """Discover Microsoft Active Directory Forest Backup Jobs

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/discoverProtectingJobs` endpoint
    finds backup jobs that already include the specified domain controllers. The response groups the
    domain controllers by backup job.<p>The request does not save any data and does not require the
    forest to be added to the inventory. Run the request after you confirm the domain controller
    mappings returned by the [Discover Microsoft Active Directory Forest](Inventory-
    Browser#operation/DiscoverActiveDirectoryForest) request. In the request body, specify the
    `domainControllers` array from the discovery result with the mappings that you
    confirmed.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryProtectingJobsDiscoverySpec): Settings for discovery of backup jobs
            that already include the specified domain controllers. Specify the `domainControllers`
            array from the forest discovery result. Veeam Backup & Replication skips domain
            controllers without `mapping`. The request does not save any data.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActiveDirectoryProtectingJobsDiscoveryResult | Error]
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
    body: ActiveDirectoryProtectingJobsDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> ActiveDirectoryProtectingJobsDiscoveryResult | Error | None:
    """Discover Microsoft Active Directory Forest Backup Jobs

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/discoverProtectingJobs` endpoint
    finds backup jobs that already include the specified domain controllers. The response groups the
    domain controllers by backup job.<p>The request does not save any data and does not require the
    forest to be added to the inventory. Run the request after you confirm the domain controller
    mappings returned by the [Discover Microsoft Active Directory Forest](Inventory-
    Browser#operation/DiscoverActiveDirectoryForest) request. In the request body, specify the
    `domainControllers` array from the discovery result with the mappings that you
    confirmed.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryProtectingJobsDiscoverySpec): Settings for discovery of backup jobs
            that already include the specified domain controllers. Specify the `domainControllers`
            array from the forest discovery result. Veeam Backup & Replication skips domain
            controllers without `mapping`. The request does not save any data.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActiveDirectoryProtectingJobsDiscoveryResult | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ActiveDirectoryProtectingJobsDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> Response[ActiveDirectoryProtectingJobsDiscoveryResult | Error]:
    """Discover Microsoft Active Directory Forest Backup Jobs

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/discoverProtectingJobs` endpoint
    finds backup jobs that already include the specified domain controllers. The response groups the
    domain controllers by backup job.<p>The request does not save any data and does not require the
    forest to be added to the inventory. Run the request after you confirm the domain controller
    mappings returned by the [Discover Microsoft Active Directory Forest](Inventory-
    Browser#operation/DiscoverActiveDirectoryForest) request. In the request body, specify the
    `domainControllers` array from the discovery result with the mappings that you
    confirmed.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryProtectingJobsDiscoverySpec): Settings for discovery of backup jobs
            that already include the specified domain controllers. Specify the `domainControllers`
            array from the forest discovery result. Veeam Backup & Replication skips domain
            controllers without `mapping`. The request does not save any data.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActiveDirectoryProtectingJobsDiscoveryResult | Error]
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
    body: ActiveDirectoryProtectingJobsDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> ActiveDirectoryProtectingJobsDiscoveryResult | Error | None:
    """Discover Microsoft Active Directory Forest Backup Jobs

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/discoverProtectingJobs` endpoint
    finds backup jobs that already include the specified domain controllers. The response groups the
    domain controllers by backup job.<p>The request does not save any data and does not require the
    forest to be added to the inventory. Run the request after you confirm the domain controller
    mappings returned by the [Discover Microsoft Active Directory Forest](Inventory-
    Browser#operation/DiscoverActiveDirectoryForest) request. In the request body, specify the
    `domainControllers` array from the discovery result with the mappings that you
    confirmed.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryProtectingJobsDiscoverySpec): Settings for discovery of backup jobs
            that already include the specified domain controllers. Specify the `domainControllers`
            array from the forest discovery result. Veeam Backup & Replication skips domain
            controllers without `mapping`. The request does not save any data.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActiveDirectoryProtectingJobsDiscoveryResult | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
