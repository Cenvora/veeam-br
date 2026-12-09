from http import HTTPStatus
from typing import Any, cast

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.inventory_resource_tag_deletion_spec import (
    InventoryResourceTagDeletionSpec,
)
from ...types import Response


def _get_kwargs(
    *,
    body: InventoryResourceTagDeletionSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/inventory/resourceTags/unassign",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Any | Error | None:
    if response.status_code == 204:
        response_204 = cast(Any, None)
        return response_204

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
) -> Response[Any | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: InventoryResourceTagDeletionSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Any | Error]:
    """Remove Inventory Object Tags

     The HTTP POST request to the `/api/v1/inventory/resourceTags/unassign` endpoint removes tags from an
    inventory object. If a removed value has no assignments left, Veeam Backup & Replication deletes the
    value unless its tag definition keeps unassigned values.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (InventoryResourceTagDeletionSpec): Settings for removing tags from an inventory
            object.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    body: InventoryResourceTagDeletionSpec,
    x_api_version: str = "1.3-rev3",
) -> Any | Error | None:
    """Remove Inventory Object Tags

     The HTTP POST request to the `/api/v1/inventory/resourceTags/unassign` endpoint removes tags from an
    inventory object. If a removed value has no assignments left, Veeam Backup & Replication deletes the
    value unless its tag definition keeps unassigned values.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (InventoryResourceTagDeletionSpec): Settings for removing tags from an inventory
            object.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: InventoryResourceTagDeletionSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Any | Error]:
    """Remove Inventory Object Tags

     The HTTP POST request to the `/api/v1/inventory/resourceTags/unassign` endpoint removes tags from an
    inventory object. If a removed value has no assignments left, Veeam Backup & Replication deletes the
    value unless its tag definition keeps unassigned values.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (InventoryResourceTagDeletionSpec): Settings for removing tags from an inventory
            object.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | Error]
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
    body: InventoryResourceTagDeletionSpec,
    x_api_version: str = "1.3-rev3",
) -> Any | Error | None:
    """Remove Inventory Object Tags

     The HTTP POST request to the `/api/v1/inventory/resourceTags/unassign` endpoint removes tags from an
    inventory object. If a removed value has no assignments left, Veeam Backup & Replication deletes the
    value unless its tag definition keeps unassigned values.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (InventoryResourceTagDeletionSpec): Settings for removing tags from an inventory
            object.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
