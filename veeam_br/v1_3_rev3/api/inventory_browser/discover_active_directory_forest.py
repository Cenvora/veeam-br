from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.active_directory_forest_discovery_result import (
    ActiveDirectoryForestDiscoveryResult,
)
from ...models.active_directory_forest_discovery_spec import (
    ActiveDirectoryForestDiscoverySpec,
)
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: ActiveDirectoryForestDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/inventory/activeDirectory/discoverForest",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ActiveDirectoryForestDiscoveryResult | Error | None:
    if response.status_code == 200:
        response_200 = ActiveDirectoryForestDiscoveryResult.from_dict(response.json())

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
) -> Response[ActiveDirectoryForestDiscoveryResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ActiveDirectoryForestDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> Response[ActiveDirectoryForestDiscoveryResult | Error]:
    """Discover Microsoft Active Directory Forest

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/discoverForest` endpoint discovers
    the topology of an Active Directory forest that is not added to the inventory yet. For each
    discovered domain controller, Veeam Backup & Replication suggests a machine to which the domain
    controller can be mapped.<p>Veeam Backup & Replication connects to the forest over LDAPS and does
    not save any data, except in one case. If you confirm the certificate of an untrusted domain
    controller in `certificateThumbprint`, Veeam Backup & Replication saves the certificate authorities
    of the forest, so the next requests and the scheduled rescans do not require confirmation.</p><p>To
    add the forest, run the [Add Microsoft Active Directory Forest](Inventory-
    Browser#operation/CreateActiveDirectoryForest) request. In the request body, specify
    `rootDomainFqdn`, `rootDomainAdId` and `domainControllers` from the response, and the ID of the
    credentials record that you want to use in `credentialsId`. You can edit the suggested mappings
    before you add the forest.</p><p>To discover mappings again only for specific domain controllers,
    specify the objectGUIDs of these domain controllers in `dcObjectGuids`. In this case, the response
    contains mapping suggestions only for these domain controllers.</p><p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestDiscoverySpec): Settings for discovery of an Active Directory
            forest. If you confirm an untrusted domain controller certificate, Veeam Backup &
            Replication saves the certificate authorities of the forest. Otherwise, the request does
            not save any data.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActiveDirectoryForestDiscoveryResult | Error]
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
    body: ActiveDirectoryForestDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> ActiveDirectoryForestDiscoveryResult | Error | None:
    """Discover Microsoft Active Directory Forest

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/discoverForest` endpoint discovers
    the topology of an Active Directory forest that is not added to the inventory yet. For each
    discovered domain controller, Veeam Backup & Replication suggests a machine to which the domain
    controller can be mapped.<p>Veeam Backup & Replication connects to the forest over LDAPS and does
    not save any data, except in one case. If you confirm the certificate of an untrusted domain
    controller in `certificateThumbprint`, Veeam Backup & Replication saves the certificate authorities
    of the forest, so the next requests and the scheduled rescans do not require confirmation.</p><p>To
    add the forest, run the [Add Microsoft Active Directory Forest](Inventory-
    Browser#operation/CreateActiveDirectoryForest) request. In the request body, specify
    `rootDomainFqdn`, `rootDomainAdId` and `domainControllers` from the response, and the ID of the
    credentials record that you want to use in `credentialsId`. You can edit the suggested mappings
    before you add the forest.</p><p>To discover mappings again only for specific domain controllers,
    specify the objectGUIDs of these domain controllers in `dcObjectGuids`. In this case, the response
    contains mapping suggestions only for these domain controllers.</p><p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestDiscoverySpec): Settings for discovery of an Active Directory
            forest. If you confirm an untrusted domain controller certificate, Veeam Backup &
            Replication saves the certificate authorities of the forest. Otherwise, the request does
            not save any data.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActiveDirectoryForestDiscoveryResult | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ActiveDirectoryForestDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> Response[ActiveDirectoryForestDiscoveryResult | Error]:
    """Discover Microsoft Active Directory Forest

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/discoverForest` endpoint discovers
    the topology of an Active Directory forest that is not added to the inventory yet. For each
    discovered domain controller, Veeam Backup & Replication suggests a machine to which the domain
    controller can be mapped.<p>Veeam Backup & Replication connects to the forest over LDAPS and does
    not save any data, except in one case. If you confirm the certificate of an untrusted domain
    controller in `certificateThumbprint`, Veeam Backup & Replication saves the certificate authorities
    of the forest, so the next requests and the scheduled rescans do not require confirmation.</p><p>To
    add the forest, run the [Add Microsoft Active Directory Forest](Inventory-
    Browser#operation/CreateActiveDirectoryForest) request. In the request body, specify
    `rootDomainFqdn`, `rootDomainAdId` and `domainControllers` from the response, and the ID of the
    credentials record that you want to use in `credentialsId`. You can edit the suggested mappings
    before you add the forest.</p><p>To discover mappings again only for specific domain controllers,
    specify the objectGUIDs of these domain controllers in `dcObjectGuids`. In this case, the response
    contains mapping suggestions only for these domain controllers.</p><p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestDiscoverySpec): Settings for discovery of an Active Directory
            forest. If you confirm an untrusted domain controller certificate, Veeam Backup &
            Replication saves the certificate authorities of the forest. Otherwise, the request does
            not save any data.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActiveDirectoryForestDiscoveryResult | Error]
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
    body: ActiveDirectoryForestDiscoverySpec,
    x_api_version: str = "1.3-rev3",
) -> ActiveDirectoryForestDiscoveryResult | Error | None:
    """Discover Microsoft Active Directory Forest

     The HTTP POST request to the `/api/v1/inventory/activeDirectory/discoverForest` endpoint discovers
    the topology of an Active Directory forest that is not added to the inventory yet. For each
    discovered domain controller, Veeam Backup & Replication suggests a machine to which the domain
    controller can be mapped.<p>Veeam Backup & Replication connects to the forest over LDAPS and does
    not save any data, except in one case. If you confirm the certificate of an untrusted domain
    controller in `certificateThumbprint`, Veeam Backup & Replication saves the certificate authorities
    of the forest, so the next requests and the scheduled rescans do not require confirmation.</p><p>To
    add the forest, run the [Add Microsoft Active Directory Forest](Inventory-
    Browser#operation/CreateActiveDirectoryForest) request. In the request body, specify
    `rootDomainFqdn`, `rootDomainAdId` and `domainControllers` from the response, and the ID of the
    credentials record that you want to use in `credentialsId`. You can edit the suggested mappings
    before you add the forest.</p><p>To discover mappings again only for specific domain controllers,
    specify the objectGUIDs of these domain controllers in `dcObjectGuids`. In this case, the response
    contains mapping suggestions only for these domain controllers.</p><p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ActiveDirectoryForestDiscoverySpec): Settings for discovery of an Active Directory
            forest. If you confirm an untrusted domain controller certificate, Veeam Backup &
            Replication saves the certificate authorities of the forest. Otherwise, the request does
            not save any data.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActiveDirectoryForestDiscoveryResult | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
