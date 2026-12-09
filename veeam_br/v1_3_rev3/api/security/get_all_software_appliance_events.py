import datetime
from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.e_software_appliance_events_filters_order_column import (
    ESoftwareApplianceEventsFiltersOrderColumn,
)
from ...models.error import Error
from ...models.software_appliance_events_result import SoftwareApplianceEventsResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: ESoftwareApplianceEventsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    created_by_filter: str | Unset = UNSET,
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

    json_created_after_filter: str | Unset = UNSET
    if not isinstance(created_after_filter, Unset):
        json_created_after_filter = created_after_filter.isoformat()
    params["createdAfterFilter"] = json_created_after_filter

    json_created_before_filter: str | Unset = UNSET
    if not isinstance(created_before_filter, Unset):
        json_created_before_filter = created_before_filter.isoformat()
    params["createdBeforeFilter"] = json_created_before_filter

    params["createdByFilter"] = created_by_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/security/softwareApplianceEvents",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | SoftwareApplianceEventsResult | None:
    if response.status_code == 200:
        response_200 = SoftwareApplianceEventsResult.from_dict(response.json())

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
) -> Response[Error | SoftwareApplianceEventsResult]:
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
    order_column: ESoftwareApplianceEventsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    created_by_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SoftwareApplianceEventsResult]:
    """Get All Software Appliance Events

     The HTTP GET request to the `/api/v1/security/softwareApplianceEvents` endpoint gets an array of
    events reported by Veeam Software Appliances, Veeam Infrastructure Appliances and Veeam Hardened
    Appliances. These events cover the following operation types&#58;<ul> <li>Sign-in attempts and
    automatic account lock</li> <li>Changes made by the appliance security officer</li> <li>Storage
    consumption alerts</li></ul> <p>Approval events are not returned. To get them, use the [Get All
    Approval Events](Security#operation/GetAllApprovalEvents) request.</p> <p>**Available to**&#58;
    Backup Administrator, Security Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (ESoftwareApplianceEventsFiltersOrderColumn | Unset): Sorts Veeam Software
            Appliance events by one of the event parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        created_by_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SoftwareApplianceEventsResult]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
        created_after_filter=created_after_filter,
        created_before_filter=created_before_filter,
        created_by_filter=created_by_filter,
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
    order_column: ESoftwareApplianceEventsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    created_by_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | SoftwareApplianceEventsResult | None:
    """Get All Software Appliance Events

     The HTTP GET request to the `/api/v1/security/softwareApplianceEvents` endpoint gets an array of
    events reported by Veeam Software Appliances, Veeam Infrastructure Appliances and Veeam Hardened
    Appliances. These events cover the following operation types&#58;<ul> <li>Sign-in attempts and
    automatic account lock</li> <li>Changes made by the appliance security officer</li> <li>Storage
    consumption alerts</li></ul> <p>Approval events are not returned. To get them, use the [Get All
    Approval Events](Security#operation/GetAllApprovalEvents) request.</p> <p>**Available to**&#58;
    Backup Administrator, Security Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (ESoftwareApplianceEventsFiltersOrderColumn | Unset): Sorts Veeam Software
            Appliance events by one of the event parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        created_by_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SoftwareApplianceEventsResult
    """

    return sync_detailed(
        client=client,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
        created_after_filter=created_after_filter,
        created_before_filter=created_before_filter,
        created_by_filter=created_by_filter,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: ESoftwareApplianceEventsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    created_by_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | SoftwareApplianceEventsResult]:
    """Get All Software Appliance Events

     The HTTP GET request to the `/api/v1/security/softwareApplianceEvents` endpoint gets an array of
    events reported by Veeam Software Appliances, Veeam Infrastructure Appliances and Veeam Hardened
    Appliances. These events cover the following operation types&#58;<ul> <li>Sign-in attempts and
    automatic account lock</li> <li>Changes made by the appliance security officer</li> <li>Storage
    consumption alerts</li></ul> <p>Approval events are not returned. To get them, use the [Get All
    Approval Events](Security#operation/GetAllApprovalEvents) request.</p> <p>**Available to**&#58;
    Backup Administrator, Security Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (ESoftwareApplianceEventsFiltersOrderColumn | Unset): Sorts Veeam Software
            Appliance events by one of the event parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        created_by_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | SoftwareApplianceEventsResult]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
        created_after_filter=created_after_filter,
        created_before_filter=created_before_filter,
        created_by_filter=created_by_filter,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: ESoftwareApplianceEventsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    created_by_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | SoftwareApplianceEventsResult | None:
    """Get All Software Appliance Events

     The HTTP GET request to the `/api/v1/security/softwareApplianceEvents` endpoint gets an array of
    events reported by Veeam Software Appliances, Veeam Infrastructure Appliances and Veeam Hardened
    Appliances. These events cover the following operation types&#58;<ul> <li>Sign-in attempts and
    automatic account lock</li> <li>Changes made by the appliance security officer</li> <li>Storage
    consumption alerts</li></ul> <p>Approval events are not returned. To get them, use the [Get All
    Approval Events](Security#operation/GetAllApprovalEvents) request.</p> <p>**Available to**&#58;
    Backup Administrator, Security Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (ESoftwareApplianceEventsFiltersOrderColumn | Unset): Sorts Veeam Software
            Appliance events by one of the event parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        created_by_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | SoftwareApplianceEventsResult
    """

    return (
        await asyncio_detailed(
            client=client,
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            created_after_filter=created_after_filter,
            created_before_filter=created_before_filter,
            created_by_filter=created_by_filter,
            x_api_version=x_api_version,
        )
    ).parsed
