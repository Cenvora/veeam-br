from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.best_practices_compliance_result import BestPracticesComplianceResult
from ...models.e_best_practice_group import EBestPracticeGroup
from ...models.e_best_practice_status import EBestPracticeStatus
from ...models.e_best_practice_type import EBestPracticeType
from ...models.e_best_practices_filters_order_column import (
    EBestPracticesFiltersOrderColumn,
)
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EBestPracticesFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    status_filter: list[EBestPracticeStatus] | Unset = UNSET,
    type_filter: list[EBestPracticeType] | Unset = UNSET,
    group_filter: list[EBestPracticeGroup] | Unset = UNSET,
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

    params["nameFilter"] = name_filter

    json_status_filter: list[str] | Unset = UNSET
    if not isinstance(status_filter, Unset):
        json_status_filter = []
        for status_filter_item_data in status_filter:
            status_filter_item = status_filter_item_data.value
            json_status_filter.append(status_filter_item)

    params["statusFilter"] = json_status_filter

    json_type_filter: list[str] | Unset = UNSET
    if not isinstance(type_filter, Unset):
        json_type_filter = []
        for type_filter_item_data in type_filter:
            type_filter_item = type_filter_item_data.value
            json_type_filter.append(type_filter_item)

    params["typeFilter"] = json_type_filter

    json_group_filter: list[str] | Unset = UNSET
    if not isinstance(group_filter, Unset):
        json_group_filter = []
        for group_filter_item_data in group_filter:
            group_filter_item = group_filter_item_data.value
            json_group_filter.append(group_filter_item)

    params["groupFilter"] = json_group_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/securityAnalyzer/bestPractices",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> BestPracticesComplianceResult | Error | None:
    if response.status_code == 200:
        response_200 = BestPracticesComplianceResult.from_dict(response.json())

        return response_200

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
) -> Response[BestPracticesComplianceResult | Error]:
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
    order_column: EBestPracticesFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    status_filter: list[EBestPracticeStatus] | Unset = UNSET,
    type_filter: list[EBestPracticeType] | Unset = UNSET,
    group_filter: list[EBestPracticeGroup] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[BestPracticesComplianceResult | Error]:
    """Get Security & Compliance Analyzer Results

     The HTTP GET request to the `/api/v1/securityAnalyzer/bestPractices` endpoint gets best practices
    compliance result from the backup server.<p>**Available to**&#58; Backup Administrator, Security
    Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EBestPracticesFiltersOrderColumn | Unset): Sorts best practices by one of
            the best practice parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        status_filter (list[EBestPracticeStatus] | Unset):
        type_filter (list[EBestPracticeType] | Unset):
        group_filter (list[EBestPracticeGroup] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BestPracticesComplianceResult | Error]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
        status_filter=status_filter,
        type_filter=type_filter,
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
    order_column: EBestPracticesFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    status_filter: list[EBestPracticeStatus] | Unset = UNSET,
    type_filter: list[EBestPracticeType] | Unset = UNSET,
    group_filter: list[EBestPracticeGroup] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> BestPracticesComplianceResult | Error | None:
    """Get Security & Compliance Analyzer Results

     The HTTP GET request to the `/api/v1/securityAnalyzer/bestPractices` endpoint gets best practices
    compliance result from the backup server.<p>**Available to**&#58; Backup Administrator, Security
    Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EBestPracticesFiltersOrderColumn | Unset): Sorts best practices by one of
            the best practice parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        status_filter (list[EBestPracticeStatus] | Unset):
        type_filter (list[EBestPracticeType] | Unset):
        group_filter (list[EBestPracticeGroup] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BestPracticesComplianceResult | Error
    """

    return sync_detailed(
        client=client,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
        status_filter=status_filter,
        type_filter=type_filter,
        group_filter=group_filter,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EBestPracticesFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    status_filter: list[EBestPracticeStatus] | Unset = UNSET,
    type_filter: list[EBestPracticeType] | Unset = UNSET,
    group_filter: list[EBestPracticeGroup] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[BestPracticesComplianceResult | Error]:
    """Get Security & Compliance Analyzer Results

     The HTTP GET request to the `/api/v1/securityAnalyzer/bestPractices` endpoint gets best practices
    compliance result from the backup server.<p>**Available to**&#58; Backup Administrator, Security
    Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EBestPracticesFiltersOrderColumn | Unset): Sorts best practices by one of
            the best practice parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        status_filter (list[EBestPracticeStatus] | Unset):
        type_filter (list[EBestPracticeType] | Unset):
        group_filter (list[EBestPracticeGroup] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[BestPracticesComplianceResult | Error]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
        status_filter=status_filter,
        type_filter=type_filter,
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
    order_column: EBestPracticesFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    status_filter: list[EBestPracticeStatus] | Unset = UNSET,
    type_filter: list[EBestPracticeType] | Unset = UNSET,
    group_filter: list[EBestPracticeGroup] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> BestPracticesComplianceResult | Error | None:
    """Get Security & Compliance Analyzer Results

     The HTTP GET request to the `/api/v1/securityAnalyzer/bestPractices` endpoint gets best practices
    compliance result from the backup server.<p>**Available to**&#58; Backup Administrator, Security
    Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EBestPracticesFiltersOrderColumn | Unset): Sorts best practices by one of
            the best practice parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        status_filter (list[EBestPracticeStatus] | Unset):
        type_filter (list[EBestPracticeType] | Unset):
        group_filter (list[EBestPracticeGroup] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        BestPracticesComplianceResult | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            status_filter=status_filter,
            type_filter=type_filter,
            group_filter=group_filter,
            x_api_version=x_api_version,
        )
    ).parsed
