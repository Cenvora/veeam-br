from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.backup_options_result import BackupOptionsResult
from ...models.e_backup_options_filters_order_column import (
    EBackupOptionsFiltersOrderColumn,
)
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EBackupOptionsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    code_filter: str | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    group_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["skip"] = skip

    params["limit"] = limit

    json_order_column: str | Unset = UNSET
    if not isinstance(order_column, Unset):
        json_order_column = order_column.value

    params["orderColumn"] = json_order_column

    params["orderAsc"] = order_asc

    params["codeFilter"] = code_filter

    params["nameFilter"] = name_filter

    params["groupFilter"] = group_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/security/backupOptions",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BackupOptionsResult | Error | None:
    if response.status_code == 200:
        response_200 = BackupOptionsResult.from_dict(response.json())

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
) -> Response[BackupOptionsResult | Error]:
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
    order_column: EBackupOptionsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    code_filter: str | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    group_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[BackupOptionsResult | Error]:
    """Get All Backup Options

     The HTTP GET request to the `/api/v1/security/backupOptions` endpoint gets an array of backup
    options.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EBackupOptionsFiltersOrderColumn | Unset): Sorts backup options by one of
            the backup option parameters.
        order_asc (bool | Unset):
        code_filter (str | Unset):
        name_filter (str | Unset):
        group_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BackupOptionsResult | Error]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        code_filter=code_filter,
        name_filter=name_filter,
        group_filter=group_filter,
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
    order_column: EBackupOptionsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    code_filter: str | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    group_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> BackupOptionsResult | Error | None:
    """Get All Backup Options

     The HTTP GET request to the `/api/v1/security/backupOptions` endpoint gets an array of backup
    options.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EBackupOptionsFiltersOrderColumn | Unset): Sorts backup options by one of
            the backup option parameters.
        order_asc (bool | Unset):
        code_filter (str | Unset):
        name_filter (str | Unset):
        group_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BackupOptionsResult | Error
    """

    return sync_detailed(
        client=client,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        code_filter=code_filter,
        name_filter=name_filter,
        group_filter=group_filter,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EBackupOptionsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    code_filter: str | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    group_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[BackupOptionsResult | Error]:
    """Get All Backup Options

     The HTTP GET request to the `/api/v1/security/backupOptions` endpoint gets an array of backup
    options.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EBackupOptionsFiltersOrderColumn | Unset): Sorts backup options by one of
            the backup option parameters.
        order_asc (bool | Unset):
        code_filter (str | Unset):
        name_filter (str | Unset):
        group_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BackupOptionsResult | Error]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        code_filter=code_filter,
        name_filter=name_filter,
        group_filter=group_filter,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EBackupOptionsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    code_filter: str | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    group_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> BackupOptionsResult | Error | None:
    """Get All Backup Options

     The HTTP GET request to the `/api/v1/security/backupOptions` endpoint gets an array of backup
    options.<p>**Available to**&#58; Backup Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EBackupOptionsFiltersOrderColumn | Unset): Sorts backup options by one of
            the backup option parameters.
        order_asc (bool | Unset):
        code_filter (str | Unset):
        name_filter (str | Unset):
        group_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BackupOptionsResult | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            code_filter=code_filter,
            name_filter=name_filter,
            group_filter=group_filter,
            x_api_version=x_api_version,
        )
    ).parsed
