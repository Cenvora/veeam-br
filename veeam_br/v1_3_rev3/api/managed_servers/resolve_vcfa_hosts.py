from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.vcfa_host_discovery_result import VcfaHostDiscoveryResult
from ...models.vcfa_host_discovery_spec import VcfaHostDiscoverySpec
from ...types import Response


def _get_kwargs(
    *,
    body: VcfaHostDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/backupInfrastructure/managedServers/vcfaHosts",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | VcfaHostDiscoveryResult | None:
    if response.status_code == 200:
        response_200 = VcfaHostDiscoveryResult.from_dict(response.json())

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
) -> Response[Error | VcfaHostDiscoveryResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: VcfaHostDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | VcfaHostDiscoveryResult]:
    """Get vCenter Servers Managed by VCF Automation Server

     The HTTP POST request to the `/api/v1/backupInfrastructure/managedServers/vcfaHosts` endpoint gets
    an array of vCenter Servers managed by a specific VMware Cloud Foundation instance (through its VCF
    Automation appliance).<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (VcfaHostDiscoverySpec): Settings for discovery of vCenter Servers managed by a
            VMware Cloud Foundation Automation instance.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | VcfaHostDiscoveryResult]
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
    body: VcfaHostDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> Error | VcfaHostDiscoveryResult | None:
    """Get vCenter Servers Managed by VCF Automation Server

     The HTTP POST request to the `/api/v1/backupInfrastructure/managedServers/vcfaHosts` endpoint gets
    an array of vCenter Servers managed by a specific VMware Cloud Foundation instance (through its VCF
    Automation appliance).<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (VcfaHostDiscoverySpec): Settings for discovery of vCenter Servers managed by a
            VMware Cloud Foundation Automation instance.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | VcfaHostDiscoveryResult
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: VcfaHostDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | VcfaHostDiscoveryResult]:
    """Get vCenter Servers Managed by VCF Automation Server

     The HTTP POST request to the `/api/v1/backupInfrastructure/managedServers/vcfaHosts` endpoint gets
    an array of vCenter Servers managed by a specific VMware Cloud Foundation instance (through its VCF
    Automation appliance).<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (VcfaHostDiscoverySpec): Settings for discovery of vCenter Servers managed by a
            VMware Cloud Foundation Automation instance.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | VcfaHostDiscoveryResult]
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
    body: VcfaHostDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> Error | VcfaHostDiscoveryResult | None:
    """Get vCenter Servers Managed by VCF Automation Server

     The HTTP POST request to the `/api/v1/backupInfrastructure/managedServers/vcfaHosts` endpoint gets
    an array of vCenter Servers managed by a specific VMware Cloud Foundation instance (through its VCF
    Automation appliance).<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (VcfaHostDiscoverySpec): Settings for discovery of vCenter Servers managed by a
            VMware Cloud Foundation Automation instance.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | VcfaHostDiscoveryResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
