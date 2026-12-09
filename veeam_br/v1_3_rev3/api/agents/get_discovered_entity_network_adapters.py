from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.discovered_computer_network_adapters_result import (
    DiscoveredComputerNetworkAdaptersResult,
)
from ...models.e_inventory_permission_scope import EInventoryPermissionScope
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    entity_id: UUID,
    *,
    permission_scope: EInventoryPermissionScope | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    json_permission_scope: str | Unset = UNSET
    if not isinstance(permission_scope, Unset):
        json_permission_scope = permission_scope.value

    params["permissionScope"] = json_permission_scope

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/protectionGroups/{id}/discoveredEntities/{entity_id}/networkAdapters".format(
            id=quote(str(id), safe=""),
            entity_id=quote(str(entity_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DiscoveredComputerNetworkAdaptersResult | Error | None:
    if response.status_code == 200:
        response_200 = DiscoveredComputerNetworkAdaptersResult.from_dict(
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
) -> Response[DiscoveredComputerNetworkAdaptersResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    entity_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    permission_scope: EInventoryPermissionScope | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[DiscoveredComputerNetworkAdaptersResult | Error]:
    """Get Discovered Computer Network Adapters

     The HTTP GET request to the
    `/api/v1/agents/protectionGroups/{id}/discoveredEntities/{entityId}/networkAdapters` endpoint gets
    the network adapters of a discovered computer that has the specified `entityId`. Use the returned
    adapters to configure network mapping rules for a universal CDP policy. The discovered computer must
    have the Veeam CDP Agent installed.<p>**Available to**&#58; Backup Administrator, Restore Operator.
    Also available to custom roles that have backup or restore permissions.</p>

    Args:
        id (UUID):
        entity_id (UUID):
        permission_scope (EInventoryPermissionScope | Unset): Inventory permission scope.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DiscoveredComputerNetworkAdaptersResult | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        entity_id=entity_id,
        permission_scope=permission_scope,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    entity_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    permission_scope: EInventoryPermissionScope | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> DiscoveredComputerNetworkAdaptersResult | Error | None:
    """Get Discovered Computer Network Adapters

     The HTTP GET request to the
    `/api/v1/agents/protectionGroups/{id}/discoveredEntities/{entityId}/networkAdapters` endpoint gets
    the network adapters of a discovered computer that has the specified `entityId`. Use the returned
    adapters to configure network mapping rules for a universal CDP policy. The discovered computer must
    have the Veeam CDP Agent installed.<p>**Available to**&#58; Backup Administrator, Restore Operator.
    Also available to custom roles that have backup or restore permissions.</p>

    Args:
        id (UUID):
        entity_id (UUID):
        permission_scope (EInventoryPermissionScope | Unset): Inventory permission scope.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DiscoveredComputerNetworkAdaptersResult | Error
    """

    return sync_detailed(
        id=id,
        entity_id=entity_id,
        client=client,
        permission_scope=permission_scope,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    entity_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    permission_scope: EInventoryPermissionScope | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[DiscoveredComputerNetworkAdaptersResult | Error]:
    """Get Discovered Computer Network Adapters

     The HTTP GET request to the
    `/api/v1/agents/protectionGroups/{id}/discoveredEntities/{entityId}/networkAdapters` endpoint gets
    the network adapters of a discovered computer that has the specified `entityId`. Use the returned
    adapters to configure network mapping rules for a universal CDP policy. The discovered computer must
    have the Veeam CDP Agent installed.<p>**Available to**&#58; Backup Administrator, Restore Operator.
    Also available to custom roles that have backup or restore permissions.</p>

    Args:
        id (UUID):
        entity_id (UUID):
        permission_scope (EInventoryPermissionScope | Unset): Inventory permission scope.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DiscoveredComputerNetworkAdaptersResult | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        entity_id=entity_id,
        permission_scope=permission_scope,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    entity_id: UUID,
    *,
    client: AuthenticatedClient | Client,
    permission_scope: EInventoryPermissionScope | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> DiscoveredComputerNetworkAdaptersResult | Error | None:
    """Get Discovered Computer Network Adapters

     The HTTP GET request to the
    `/api/v1/agents/protectionGroups/{id}/discoveredEntities/{entityId}/networkAdapters` endpoint gets
    the network adapters of a discovered computer that has the specified `entityId`. Use the returned
    adapters to configure network mapping rules for a universal CDP policy. The discovered computer must
    have the Veeam CDP Agent installed.<p>**Available to**&#58; Backup Administrator, Restore Operator.
    Also available to custom roles that have backup or restore permissions.</p>

    Args:
        id (UUID):
        entity_id (UUID):
        permission_scope (EInventoryPermissionScope | Unset): Inventory permission scope.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DiscoveredComputerNetworkAdaptersResult | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            entity_id=entity_id,
            client=client,
            permission_scope=permission_scope,
            x_api_version=x_api_version,
        )
    ).parsed
