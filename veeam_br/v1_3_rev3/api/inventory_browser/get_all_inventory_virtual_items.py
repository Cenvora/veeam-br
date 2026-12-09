from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.inventory_browser_result import InventoryBrowserResult
from ...models.virtual_inventory_browser_filters import VirtualInventoryBrowserFilters
from ...types import Response


def _get_kwargs(
    *,
    body: VirtualInventoryBrowserFilters,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/inventory/virtual/all",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | InventoryBrowserResult | None:
    if response.status_code == 200:
        response_200 = InventoryBrowserResult.from_dict(response.json())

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
) -> Response[Error | InventoryBrowserResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: VirtualInventoryBrowserFilters,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | InventoryBrowserResult]:
    """Get All Virtual Inventory

     The HTTP POST request to the `/api/v1/inventory/virtual/all` endpoint gets an array of inventory
    objects of the entire infrastructure of the virtual platform specified in the request body. The
    response contains the objects of all servers and hosts of the platform in a single list, so you can
    search the whole infrastructure of the platform without browsing a specific server.<p>To browse a
    single server, run the [Get Inventory Objects](Inventory-Browser#operation/GetInventoryObjects)
    request. To browse Veeam Agents inventory, run the [Get All Physical Inventory](Inventory-
    Browser#operation/GetAllInventoryPhysicalItems) request.</p><p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (VirtualInventoryBrowserFilters): Filters for browsing the entire infrastructure of a
            virtual platform.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | InventoryBrowserResult]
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
    body: VirtualInventoryBrowserFilters,
    x_api_version: str = "1.3-rev3",
) -> Error | InventoryBrowserResult | None:
    """Get All Virtual Inventory

     The HTTP POST request to the `/api/v1/inventory/virtual/all` endpoint gets an array of inventory
    objects of the entire infrastructure of the virtual platform specified in the request body. The
    response contains the objects of all servers and hosts of the platform in a single list, so you can
    search the whole infrastructure of the platform without browsing a specific server.<p>To browse a
    single server, run the [Get Inventory Objects](Inventory-Browser#operation/GetInventoryObjects)
    request. To browse Veeam Agents inventory, run the [Get All Physical Inventory](Inventory-
    Browser#operation/GetAllInventoryPhysicalItems) request.</p><p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (VirtualInventoryBrowserFilters): Filters for browsing the entire infrastructure of a
            virtual platform.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | InventoryBrowserResult
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: VirtualInventoryBrowserFilters,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | InventoryBrowserResult]:
    """Get All Virtual Inventory

     The HTTP POST request to the `/api/v1/inventory/virtual/all` endpoint gets an array of inventory
    objects of the entire infrastructure of the virtual platform specified in the request body. The
    response contains the objects of all servers and hosts of the platform in a single list, so you can
    search the whole infrastructure of the platform without browsing a specific server.<p>To browse a
    single server, run the [Get Inventory Objects](Inventory-Browser#operation/GetInventoryObjects)
    request. To browse Veeam Agents inventory, run the [Get All Physical Inventory](Inventory-
    Browser#operation/GetAllInventoryPhysicalItems) request.</p><p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (VirtualInventoryBrowserFilters): Filters for browsing the entire infrastructure of a
            virtual platform.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | InventoryBrowserResult]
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
    body: VirtualInventoryBrowserFilters,
    x_api_version: str = "1.3-rev3",
) -> Error | InventoryBrowserResult | None:
    """Get All Virtual Inventory

     The HTTP POST request to the `/api/v1/inventory/virtual/all` endpoint gets an array of inventory
    objects of the entire infrastructure of the virtual platform specified in the request body. The
    response contains the objects of all servers and hosts of the platform in a single list, so you can
    search the whole infrastructure of the platform without browsing a specific server.<p>To browse a
    single server, run the [Get Inventory Objects](Inventory-Browser#operation/GetInventoryObjects)
    request. To browse Veeam Agents inventory, run the [Get All Physical Inventory](Inventory-
    Browser#operation/GetAllInventoryPhysicalItems) request.</p><p>**Available to**&#58; Backup
    Administrator, Backup Operator, Restore Operator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (VirtualInventoryBrowserFilters): Filters for browsing the entire infrastructure of a
            virtual platform.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | InventoryBrowserResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
