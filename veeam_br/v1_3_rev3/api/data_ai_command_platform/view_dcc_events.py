import datetime
from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dcc_events_result import DccEventsResult
from ...models.e_dcc_event import EDccEvent
from ...models.e_dcc_event_type import EDccEventType
from ...models.e_dcc_events_filters_order_column import EDccEventsFiltersOrderColumn
from ...models.e_session_result import ESessionResult
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EDccEventsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    type_filter: list[EDccEventType] | Unset = UNSET,
    status_filter: list[ESessionResult] | Unset = UNSET,
    dcc_event_filter: list[EDccEvent] | Unset = UNSET,
    event_after_time_utc_filter: datetime.datetime | Unset = UNSET,
    event_before_time_utc_filter: datetime.datetime | Unset = UNSET,
    details_filter: str | Unset = UNSET,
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

    json_type_filter: list[str] | Unset = UNSET
    if not isinstance(type_filter, Unset):
        json_type_filter = []
        for type_filter_item_data in type_filter:
            type_filter_item = type_filter_item_data.value
            json_type_filter.append(type_filter_item)

    params["typeFilter"] = json_type_filter

    json_status_filter: list[str] | Unset = UNSET
    if not isinstance(status_filter, Unset):
        json_status_filter = []
        for status_filter_item_data in status_filter:
            status_filter_item = status_filter_item_data.value
            json_status_filter.append(status_filter_item)

    params["statusFilter"] = json_status_filter

    json_dcc_event_filter: list[str] | Unset = UNSET
    if not isinstance(dcc_event_filter, Unset):
        json_dcc_event_filter = []
        for dcc_event_filter_item_data in dcc_event_filter:
            dcc_event_filter_item = dcc_event_filter_item_data.value
            json_dcc_event_filter.append(dcc_event_filter_item)

    params["dccEventFilter"] = json_dcc_event_filter

    json_event_after_time_utc_filter: str | Unset = UNSET
    if not isinstance(event_after_time_utc_filter, Unset):
        json_event_after_time_utc_filter = event_after_time_utc_filter.isoformat()
    params["eventAfterTimeUtcFilter"] = json_event_after_time_utc_filter

    json_event_before_time_utc_filter: str | Unset = UNSET
    if not isinstance(event_before_time_utc_filter, Unset):
        json_event_before_time_utc_filter = event_before_time_utc_filter.isoformat()
    params["eventBeforeTimeUtcFilter"] = json_event_before_time_utc_filter

    params["detailsFilter"] = details_filter

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/dataCommandCenter/events",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> DccEventsResult | Error | None:
    if response.status_code == 200:
        response_200 = DccEventsResult.from_dict(response.json())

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
) -> Response[DccEventsResult | Error]:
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
    order_column: EDccEventsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    type_filter: list[EDccEventType] | Unset = UNSET,
    status_filter: list[ESessionResult] | Unset = UNSET,
    dcc_event_filter: list[EDccEvent] | Unset = UNSET,
    event_after_time_utc_filter: datetime.datetime | Unset = UNSET,
    event_before_time_utc_filter: datetime.datetime | Unset = UNSET,
    details_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[DccEventsResult | Error]:
    """Get All DataAI Command Platform Events

     The HTTP GET request to the `/api/v1/dataCommandCenter/events` endpoint gets an array of all DataAI
    Command Platform events created on the backup server.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EDccEventsFiltersOrderColumn | Unset): Sorts DataAI Command Platform events
            by one of the event parameters.
        order_asc (bool | Unset):
        type_filter (list[EDccEventType] | Unset):
        status_filter (list[ESessionResult] | Unset):
        dcc_event_filter (list[EDccEvent] | Unset):
        event_after_time_utc_filter (datetime.datetime | Unset):
        event_before_time_utc_filter (datetime.datetime | Unset):
        details_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DccEventsResult | Error]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        type_filter=type_filter,
        status_filter=status_filter,
        dcc_event_filter=dcc_event_filter,
        event_after_time_utc_filter=event_after_time_utc_filter,
        event_before_time_utc_filter=event_before_time_utc_filter,
        details_filter=details_filter,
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
    order_column: EDccEventsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    type_filter: list[EDccEventType] | Unset = UNSET,
    status_filter: list[ESessionResult] | Unset = UNSET,
    dcc_event_filter: list[EDccEvent] | Unset = UNSET,
    event_after_time_utc_filter: datetime.datetime | Unset = UNSET,
    event_before_time_utc_filter: datetime.datetime | Unset = UNSET,
    details_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> DccEventsResult | Error | None:
    """Get All DataAI Command Platform Events

     The HTTP GET request to the `/api/v1/dataCommandCenter/events` endpoint gets an array of all DataAI
    Command Platform events created on the backup server.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EDccEventsFiltersOrderColumn | Unset): Sorts DataAI Command Platform events
            by one of the event parameters.
        order_asc (bool | Unset):
        type_filter (list[EDccEventType] | Unset):
        status_filter (list[ESessionResult] | Unset):
        dcc_event_filter (list[EDccEvent] | Unset):
        event_after_time_utc_filter (datetime.datetime | Unset):
        event_before_time_utc_filter (datetime.datetime | Unset):
        details_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DccEventsResult | Error
    """

    return sync_detailed(
        client=client,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        type_filter=type_filter,
        status_filter=status_filter,
        dcc_event_filter=dcc_event_filter,
        event_after_time_utc_filter=event_after_time_utc_filter,
        event_before_time_utc_filter=event_before_time_utc_filter,
        details_filter=details_filter,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EDccEventsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    type_filter: list[EDccEventType] | Unset = UNSET,
    status_filter: list[ESessionResult] | Unset = UNSET,
    dcc_event_filter: list[EDccEvent] | Unset = UNSET,
    event_after_time_utc_filter: datetime.datetime | Unset = UNSET,
    event_before_time_utc_filter: datetime.datetime | Unset = UNSET,
    details_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[DccEventsResult | Error]:
    """Get All DataAI Command Platform Events

     The HTTP GET request to the `/api/v1/dataCommandCenter/events` endpoint gets an array of all DataAI
    Command Platform events created on the backup server.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EDccEventsFiltersOrderColumn | Unset): Sorts DataAI Command Platform events
            by one of the event parameters.
        order_asc (bool | Unset):
        type_filter (list[EDccEventType] | Unset):
        status_filter (list[ESessionResult] | Unset):
        dcc_event_filter (list[EDccEvent] | Unset):
        event_after_time_utc_filter (datetime.datetime | Unset):
        event_before_time_utc_filter (datetime.datetime | Unset):
        details_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DccEventsResult | Error]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        type_filter=type_filter,
        status_filter=status_filter,
        dcc_event_filter=dcc_event_filter,
        event_after_time_utc_filter=event_after_time_utc_filter,
        event_before_time_utc_filter=event_before_time_utc_filter,
        details_filter=details_filter,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EDccEventsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    type_filter: list[EDccEventType] | Unset = UNSET,
    status_filter: list[ESessionResult] | Unset = UNSET,
    dcc_event_filter: list[EDccEvent] | Unset = UNSET,
    event_after_time_utc_filter: datetime.datetime | Unset = UNSET,
    event_before_time_utc_filter: datetime.datetime | Unset = UNSET,
    details_filter: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> DccEventsResult | Error | None:
    """Get All DataAI Command Platform Events

     The HTTP GET request to the `/api/v1/dataCommandCenter/events` endpoint gets an array of all DataAI
    Command Platform events created on the backup server.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EDccEventsFiltersOrderColumn | Unset): Sorts DataAI Command Platform events
            by one of the event parameters.
        order_asc (bool | Unset):
        type_filter (list[EDccEventType] | Unset):
        status_filter (list[ESessionResult] | Unset):
        dcc_event_filter (list[EDccEvent] | Unset):
        event_after_time_utc_filter (datetime.datetime | Unset):
        event_before_time_utc_filter (datetime.datetime | Unset):
        details_filter (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DccEventsResult | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            type_filter=type_filter,
            status_filter=status_filter,
            dcc_event_filter=dcc_event_filter,
            event_after_time_utc_filter=event_after_time_utc_filter,
            event_before_time_utc_filter=event_before_time_utc_filter,
            details_filter=details_filter,
            x_api_version=x_api_version,
        )
    ).parsed
