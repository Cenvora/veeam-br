from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.resource_tag_definitions_result import ResourceTagDefinitionsResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_asc: bool | Unset = True,
    key_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["skip"] = skip

    params["limit"] = limit

    params["orderAsc"] = order_asc

    params["keyFilter"] = key_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/resourceTags/definitions",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | ResourceTagDefinitionsResult | None:
    if response.status_code == 200:
        response_200 = ResourceTagDefinitionsResult.from_dict(response.json())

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
) -> Response[Error | ResourceTagDefinitionsResult]:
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
    order_asc: bool | Unset = True,
    key_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ResourceTagDefinitionsResult]:
    """Get All Tag Definitions

     The HTTP GET request to the `/api/v1/resourceTags/definitions` endpoint gets an array of all tag
    definitions. Each definition is a tag key with the settings that apply to all values of the key. To
    get definitions whose key starts with a specific prefix, use the `keyFilter`
    parameter.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_asc (bool | Unset):  Default: True.
        key_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResourceTagDefinitionsResult]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        order_asc=order_asc,
        key_filter=key_filter,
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
    order_asc: bool | Unset = True,
    key_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | ResourceTagDefinitionsResult | None:
    """Get All Tag Definitions

     The HTTP GET request to the `/api/v1/resourceTags/definitions` endpoint gets an array of all tag
    definitions. Each definition is a tag key with the settings that apply to all values of the key. To
    get definitions whose key starts with a specific prefix, use the `keyFilter`
    parameter.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_asc (bool | Unset):  Default: True.
        key_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResourceTagDefinitionsResult
    """

    return sync_detailed(
        client=client,
        skip=skip,
        limit=limit,
        order_asc=order_asc,
        key_filter=key_filter,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_asc: bool | Unset = True,
    key_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ResourceTagDefinitionsResult]:
    """Get All Tag Definitions

     The HTTP GET request to the `/api/v1/resourceTags/definitions` endpoint gets an array of all tag
    definitions. Each definition is a tag key with the settings that apply to all values of the key. To
    get definitions whose key starts with a specific prefix, use the `keyFilter`
    parameter.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_asc (bool | Unset):  Default: True.
        key_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResourceTagDefinitionsResult]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        order_asc=order_asc,
        key_filter=key_filter,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_asc: bool | Unset = True,
    key_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | ResourceTagDefinitionsResult | None:
    """Get All Tag Definitions

     The HTTP GET request to the `/api/v1/resourceTags/definitions` endpoint gets an array of all tag
    definitions. Each definition is a tag key with the settings that apply to all values of the key. To
    get definitions whose key starts with a specific prefix, use the `keyFilter`
    parameter.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_asc (bool | Unset):  Default: True.
        key_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResourceTagDefinitionsResult
    """

    return (
        await asyncio_detailed(
            client=client,
            skip=skip,
            limit=limit,
            order_asc=order_asc,
            key_filter=key_filter,
            x_api_version=x_api_version,
        )
    ).parsed
