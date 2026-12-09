from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_recovery_appliance_devices_result import (
    AgentRecoveryApplianceDevicesResult,
)
from ...models.e_agent_recovery_appliance_devices_order_column import (
    EAgentRecoveryApplianceDevicesOrderColumn,
)
from ...models.e_device_driver_status_type import EDeviceDriverStatusType
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EAgentRecoveryApplianceDevicesOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    status_filter: list[EDeviceDriverStatusType] | Unset = UNSET,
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

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/agents/recoveryAppliances/{id}/devices".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentRecoveryApplianceDevicesResult | Error | None:
    if response.status_code == 200:
        response_200 = AgentRecoveryApplianceDevicesResult.from_dict(response.json())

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
) -> Response[AgentRecoveryApplianceDevicesResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EAgentRecoveryApplianceDevicesOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    status_filter: list[EDeviceDriverStatusType] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[AgentRecoveryApplianceDevicesResult | Error]:
    """Get Agent Recovery Appliance Devices

     The HTTP GET request to the `/api/v1/agents/recoveryAppliances/{id}/devices` endpoint gets an array
    of devices of the agent recovery appliance that has the specified `id`.<p>**Available to**&#58;
    Backup Administrator, Restore Operator.</p>

    Args:
        id (UUID):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EAgentRecoveryApplianceDevicesOrderColumn | Unset): Sorts agent recovery
            appliance devices by one of the device parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        status_filter (list[EDeviceDriverStatusType] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRecoveryApplianceDevicesResult | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
        status_filter=status_filter,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EAgentRecoveryApplianceDevicesOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    status_filter: list[EDeviceDriverStatusType] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> AgentRecoveryApplianceDevicesResult | Error | None:
    """Get Agent Recovery Appliance Devices

     The HTTP GET request to the `/api/v1/agents/recoveryAppliances/{id}/devices` endpoint gets an array
    of devices of the agent recovery appliance that has the specified `id`.<p>**Available to**&#58;
    Backup Administrator, Restore Operator.</p>

    Args:
        id (UUID):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EAgentRecoveryApplianceDevicesOrderColumn | Unset): Sorts agent recovery
            appliance devices by one of the device parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        status_filter (list[EDeviceDriverStatusType] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRecoveryApplianceDevicesResult | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
        status_filter=status_filter,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EAgentRecoveryApplianceDevicesOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    status_filter: list[EDeviceDriverStatusType] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[AgentRecoveryApplianceDevicesResult | Error]:
    """Get Agent Recovery Appliance Devices

     The HTTP GET request to the `/api/v1/agents/recoveryAppliances/{id}/devices` endpoint gets an array
    of devices of the agent recovery appliance that has the specified `id`.<p>**Available to**&#58;
    Backup Administrator, Restore Operator.</p>

    Args:
        id (UUID):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EAgentRecoveryApplianceDevicesOrderColumn | Unset): Sorts agent recovery
            appliance devices by one of the device parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        status_filter (list[EDeviceDriverStatusType] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRecoveryApplianceDevicesResult | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
        status_filter=status_filter,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: EAgentRecoveryApplianceDevicesOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    status_filter: list[EDeviceDriverStatusType] | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> AgentRecoveryApplianceDevicesResult | Error | None:
    """Get Agent Recovery Appliance Devices

     The HTTP GET request to the `/api/v1/agents/recoveryAppliances/{id}/devices` endpoint gets an array
    of devices of the agent recovery appliance that has the specified `id`.<p>**Available to**&#58;
    Backup Administrator, Restore Operator.</p>

    Args:
        id (UUID):
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (EAgentRecoveryApplianceDevicesOrderColumn | Unset): Sorts agent recovery
            appliance devices by one of the device parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        status_filter (list[EDeviceDriverStatusType] | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRecoveryApplianceDevicesResult | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            status_filter=status_filter,
            x_api_version=x_api_version,
        )
    ).parsed
