from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.azure_helper_appliance_templates_result import (
    AzureHelperApplianceTemplatesResult,
)
from ...models.e_helper_appliance_templates_filters_order_column import (
    EHelperApplianceTemplatesFiltersOrderColumn,
)
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EHelperApplianceTemplatesFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    location_filter: str | Unset = UNSET,
    resource_group_filter: str | Unset = UNSET,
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

    params["locationFilter"] = location_filter

    params["resourceGroupFilter"] = resource_group_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/backupInfrastructure/helperApplianceTemplates",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AzureHelperApplianceTemplatesResult | Error | None:
    if response.status_code == 200:
        response_200 = AzureHelperApplianceTemplatesResult.from_dict(response.json())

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
) -> Response[AzureHelperApplianceTemplatesResult | Error]:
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
    order_column: EHelperApplianceTemplatesFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    location_filter: str | Unset = UNSET,
    resource_group_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[AzureHelperApplianceTemplatesResult | Error]:
    """Get All Helper Appliance Templates

     The HTTP GET request to the `/api/v1/backupInfrastructure/helperApplianceTemplates` endpoint gets an
    array of all helper appliance templates that are added to the backup infrastructure.<p>**Available
    to**&#58; Backup Administrator, Restore Operator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EHelperApplianceTemplatesFiltersOrderColumn | Unset): Sorts helper appliance
            templates by one of the helper appliance template parameters.
        order_asc (bool | Unset):
        location_filter (str | Unset):
        resource_group_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AzureHelperApplianceTemplatesResult | Error]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        location_filter=location_filter,
        resource_group_filter=resource_group_filter,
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
    order_column: EHelperApplianceTemplatesFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    location_filter: str | Unset = UNSET,
    resource_group_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> AzureHelperApplianceTemplatesResult | Error | None:
    """Get All Helper Appliance Templates

     The HTTP GET request to the `/api/v1/backupInfrastructure/helperApplianceTemplates` endpoint gets an
    array of all helper appliance templates that are added to the backup infrastructure.<p>**Available
    to**&#58; Backup Administrator, Restore Operator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EHelperApplianceTemplatesFiltersOrderColumn | Unset): Sorts helper appliance
            templates by one of the helper appliance template parameters.
        order_asc (bool | Unset):
        location_filter (str | Unset):
        resource_group_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AzureHelperApplianceTemplatesResult | Error
    """

    return sync_detailed(
        client=client,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        location_filter=location_filter,
        resource_group_filter=resource_group_filter,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EHelperApplianceTemplatesFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    location_filter: str | Unset = UNSET,
    resource_group_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[AzureHelperApplianceTemplatesResult | Error]:
    """Get All Helper Appliance Templates

     The HTTP GET request to the `/api/v1/backupInfrastructure/helperApplianceTemplates` endpoint gets an
    array of all helper appliance templates that are added to the backup infrastructure.<p>**Available
    to**&#58; Backup Administrator, Restore Operator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EHelperApplianceTemplatesFiltersOrderColumn | Unset): Sorts helper appliance
            templates by one of the helper appliance template parameters.
        order_asc (bool | Unset):
        location_filter (str | Unset):
        resource_group_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AzureHelperApplianceTemplatesResult | Error]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        location_filter=location_filter,
        resource_group_filter=resource_group_filter,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EHelperApplianceTemplatesFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    location_filter: str | Unset = UNSET,
    resource_group_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> AzureHelperApplianceTemplatesResult | Error | None:
    """Get All Helper Appliance Templates

     The HTTP GET request to the `/api/v1/backupInfrastructure/helperApplianceTemplates` endpoint gets an
    array of all helper appliance templates that are added to the backup infrastructure.<p>**Available
    to**&#58; Backup Administrator, Restore Operator. Also available to custom roles that have backup or
    restore permissions.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EHelperApplianceTemplatesFiltersOrderColumn | Unset): Sorts helper appliance
            templates by one of the helper appliance template parameters.
        order_asc (bool | Unset):
        location_filter (str | Unset):
        resource_group_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AzureHelperApplianceTemplatesResult | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            location_filter=location_filter,
            resource_group_filter=resource_group_filter,
            x_api_version=x_api_version,
        )
    ).parsed
