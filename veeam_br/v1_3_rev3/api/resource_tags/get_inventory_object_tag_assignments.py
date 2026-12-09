from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.e_inventory_platform_type import EInventoryPlatformType
from ...models.error import Error
from ...models.inventory_resource_tag_assignments_result import (
    InventoryResourceTagAssignmentsResult,
)
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    platform_filter: EInventoryPlatformType | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["skip"] = skip

    params["limit"] = limit

    json_platform_filter: str | Unset = UNSET
    if not isinstance(platform_filter, Unset):
        json_platform_filter = platform_filter.value

    params["platformFilter"] = json_platform_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/inventory/resourceTags",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | InventoryResourceTagAssignmentsResult | None:
    if response.status_code == 200:
        response_200 = InventoryResourceTagAssignmentsResult.from_dict(response.json())

        return response_200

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
) -> Response[Error | InventoryResourceTagAssignmentsResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    platform_filter: EInventoryPlatformType | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | InventoryResourceTagAssignmentsResult]:
    """Get Inventory Tag Assignments

     The HTTP GET request to the `/api/v1/inventory/resourceTags` endpoint gets an array of inventory
    objects with the tags assigned directly to them. To get objects of one platform only, use the
    `platformFilter` parameter.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        platform_filter (EInventoryPlatformType | Unset): Platform type of inventory object.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | InventoryResourceTagAssignmentsResult]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        platform_filter=platform_filter,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    platform_filter: EInventoryPlatformType | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | InventoryResourceTagAssignmentsResult | None:
    """Get Inventory Tag Assignments

     The HTTP GET request to the `/api/v1/inventory/resourceTags` endpoint gets an array of inventory
    objects with the tags assigned directly to them. To get objects of one platform only, use the
    `platformFilter` parameter.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        platform_filter (EInventoryPlatformType | Unset): Platform type of inventory object.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | InventoryResourceTagAssignmentsResult
    """

    return sync_detailed(
        client=client,
        skip=skip,
        limit=limit,
        platform_filter=platform_filter,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    platform_filter: EInventoryPlatformType | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | InventoryResourceTagAssignmentsResult]:
    """Get Inventory Tag Assignments

     The HTTP GET request to the `/api/v1/inventory/resourceTags` endpoint gets an array of inventory
    objects with the tags assigned directly to them. To get objects of one platform only, use the
    `platformFilter` parameter.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        platform_filter (EInventoryPlatformType | Unset): Platform type of inventory object.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | InventoryResourceTagAssignmentsResult]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        platform_filter=platform_filter,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    platform_filter: EInventoryPlatformType | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | InventoryResourceTagAssignmentsResult | None:
    """Get Inventory Tag Assignments

     The HTTP GET request to the `/api/v1/inventory/resourceTags` endpoint gets an array of inventory
    objects with the tags assigned directly to them. To get objects of one platform only, use the
    `platformFilter` parameter.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        platform_filter (EInventoryPlatformType | Unset): Platform type of inventory object.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | InventoryResourceTagAssignmentsResult
    """

    return (
        await asyncio_detailed(
            client=client,
            skip=skip,
            limit=limit,
            platform_filter=platform_filter,
            x_api_version=x_api_version,
        )
    ).parsed
