from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.job_sources_size_calculation_spec import JobSourcesSizeCalculationSpec
from ...models.job_sources_size_calculation_task_model import (
    JobSourcesSizeCalculationTaskModel,
)
from ...types import Response


def _get_kwargs(
    *,
    body: JobSourcesSizeCalculationSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/jobs/sourcesSize/calculate",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | JobSourcesSizeCalculationTaskModel | None:
    if response.status_code == 201:
        response_201 = JobSourcesSizeCalculationTaskModel.from_dict(response.json())

        return response_201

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
) -> Response[Error | JobSourcesSizeCalculationTaskModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: JobSourcesSizeCalculationSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | JobSourcesSizeCalculationTaskModel]:
    """Calculate Job Objects Size

     The HTTP POST request to the `/api/v1/jobs/sourcesSize/calculate` endpoint starts a task that
    calculates the size of objects added to a job. Veeam Backup & Replication expands VM containers to
    VMs, does not count excluded VMs and disks, and counts only the objects that you have access to. To
    get the calculated sizes, track the task with the [Get Task](Tasks#operation/GetTask) request. The
    task adds the sizes to the `items` array one by one.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (JobSourcesSizeCalculationSpec): Settings for calculating the size of objects added
            to a job.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | JobSourcesSizeCalculationTaskModel]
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
    body: JobSourcesSizeCalculationSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | JobSourcesSizeCalculationTaskModel | None:
    """Calculate Job Objects Size

     The HTTP POST request to the `/api/v1/jobs/sourcesSize/calculate` endpoint starts a task that
    calculates the size of objects added to a job. Veeam Backup & Replication expands VM containers to
    VMs, does not count excluded VMs and disks, and counts only the objects that you have access to. To
    get the calculated sizes, track the task with the [Get Task](Tasks#operation/GetTask) request. The
    task adds the sizes to the `items` array one by one.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (JobSourcesSizeCalculationSpec): Settings for calculating the size of objects added
            to a job.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | JobSourcesSizeCalculationTaskModel
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: JobSourcesSizeCalculationSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | JobSourcesSizeCalculationTaskModel]:
    """Calculate Job Objects Size

     The HTTP POST request to the `/api/v1/jobs/sourcesSize/calculate` endpoint starts a task that
    calculates the size of objects added to a job. Veeam Backup & Replication expands VM containers to
    VMs, does not count excluded VMs and disks, and counts only the objects that you have access to. To
    get the calculated sizes, track the task with the [Get Task](Tasks#operation/GetTask) request. The
    task adds the sizes to the `items` array one by one.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (JobSourcesSizeCalculationSpec): Settings for calculating the size of objects added
            to a job.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | JobSourcesSizeCalculationTaskModel]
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
    body: JobSourcesSizeCalculationSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | JobSourcesSizeCalculationTaskModel | None:
    """Calculate Job Objects Size

     The HTTP POST request to the `/api/v1/jobs/sourcesSize/calculate` endpoint starts a task that
    calculates the size of objects added to a job. Veeam Backup & Replication expands VM containers to
    VMs, does not count excluded VMs and disks, and counts only the objects that you have access to. To
    get the calculated sizes, track the task with the [Get Task](Tasks#operation/GetTask) request. The
    task adds the sizes to the `items` array one by one.<p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (JobSourcesSizeCalculationSpec): Settings for calculating the size of objects added
            to a job.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | JobSourcesSizeCalculationTaskModel
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
