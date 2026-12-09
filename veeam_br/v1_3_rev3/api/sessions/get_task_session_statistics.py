from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.e_throughput_window import EThroughputWindow
from ...models.error import Error
from ...models.task_session_statistics_model import TaskSessionStatisticsModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    id: UUID,
    *,
    throughput_window: EThroughputWindow | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    json_throughput_window: str | Unset = UNSET
    if not isinstance(throughput_window, Unset):
        json_throughput_window = throughput_window.value

    params["throughputWindow"] = json_throughput_window

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/taskSessions/{id}/stats".format(
            id=quote(str(id), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | TaskSessionStatisticsModel | None:
    if response.status_code == 200:
        response_200 = TaskSessionStatisticsModel.from_dict(response.json())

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
) -> Response[Error | TaskSessionStatisticsModel]:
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
    throughput_window: EThroughputWindow | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | TaskSessionStatisticsModel]:
    """Get Task Session Statistics

     The HTTP GET request to the `/api/v1/taskSessions/{id}/stats` endpoint gets statistics of a task
    session that has the specified `id`. Statistics are currently available for CDP task sessions only;
    for other task session types the request returns the 400 error. If statistics have not been
    collected for the task session yet, the request returns the 404 error.<p>**Available to**&#58;
    Backup Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to custom
    roles that have backup or restore permissions.</p>

    Args:
        id (UUID):
        throughput_window (EThroughputWindow | Unset): Time window of the throughput series.

            | Enum Value | Description |
            |---|---|
            | EntireSession | Entire current session run, with coarse-grained time buckets. |
            | Last5Minutes | Last 5 minutes, with fine-grained time buckets. |
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TaskSessionStatisticsModel]
    """

    kwargs = _get_kwargs(
        id=id,
        throughput_window=throughput_window,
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
    throughput_window: EThroughputWindow | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | TaskSessionStatisticsModel | None:
    """Get Task Session Statistics

     The HTTP GET request to the `/api/v1/taskSessions/{id}/stats` endpoint gets statistics of a task
    session that has the specified `id`. Statistics are currently available for CDP task sessions only;
    for other task session types the request returns the 400 error. If statistics have not been
    collected for the task session yet, the request returns the 404 error.<p>**Available to**&#58;
    Backup Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to custom
    roles that have backup or restore permissions.</p>

    Args:
        id (UUID):
        throughput_window (EThroughputWindow | Unset): Time window of the throughput series.

            | Enum Value | Description |
            |---|---|
            | EntireSession | Entire current session run, with coarse-grained time buckets. |
            | Last5Minutes | Last 5 minutes, with fine-grained time buckets. |
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TaskSessionStatisticsModel
    """

    return sync_detailed(
        id=id,
        client=client,
        throughput_window=throughput_window,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    throughput_window: EThroughputWindow | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | TaskSessionStatisticsModel]:
    """Get Task Session Statistics

     The HTTP GET request to the `/api/v1/taskSessions/{id}/stats` endpoint gets statistics of a task
    session that has the specified `id`. Statistics are currently available for CDP task sessions only;
    for other task session types the request returns the 400 error. If statistics have not been
    collected for the task session yet, the request returns the 404 error.<p>**Available to**&#58;
    Backup Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to custom
    roles that have backup or restore permissions.</p>

    Args:
        id (UUID):
        throughput_window (EThroughputWindow | Unset): Time window of the throughput series.

            | Enum Value | Description |
            |---|---|
            | EntireSession | Entire current session run, with coarse-grained time buckets. |
            | Last5Minutes | Last 5 minutes, with fine-grained time buckets. |
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | TaskSessionStatisticsModel]
    """

    kwargs = _get_kwargs(
        id=id,
        throughput_window=throughput_window,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    throughput_window: EThroughputWindow | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Error | TaskSessionStatisticsModel | None:
    """Get Task Session Statistics

     The HTTP GET request to the `/api/v1/taskSessions/{id}/stats` endpoint gets statistics of a task
    session that has the specified `id`. Statistics are currently available for CDP task sessions only;
    for other task session types the request returns the 400 error. If statistics have not been
    collected for the task session yet, the request returns the 404 error.<p>**Available to**&#58;
    Backup Administrator, Backup Operator, Restore Operator, Backup Viewer. Also available to custom
    roles that have backup or restore permissions.</p>

    Args:
        id (UUID):
        throughput_window (EThroughputWindow | Unset): Time window of the throughput series.

            | Enum Value | Description |
            |---|---|
            | EntireSession | Entire current session run, with coarse-grained time buckets. |
            | Last5Minutes | Last 5 minutes, with fine-grained time buckets. |
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | TaskSessionStatisticsModel
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            throughput_window=throughput_window,
            x_api_version=x_api_version,
        )
    ).parsed
