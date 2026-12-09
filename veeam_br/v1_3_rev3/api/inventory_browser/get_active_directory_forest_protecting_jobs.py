from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.active_directory_forest_protecting_jobs_model import (
    ActiveDirectoryForestProtectingJobsModel,
)
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/inventory/activeDirectory/forests/{id}/protectingJobs".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ActiveDirectoryForestProtectingJobsModel | Error | None:
    if response.status_code == 200:
        response_200 = ActiveDirectoryForestProtectingJobsModel.from_dict(
            response.json()
        )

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
) -> Response[ActiveDirectoryForestProtectingJobsModel | Error]:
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
    x_api_version: str = "1.3-rev3",
) -> Response[ActiveDirectoryForestProtectingJobsModel | Error]:
    """Get Microsoft Active Directory Forest Protecting Jobs

     The HTTP GET request to the `/api/v1/inventory/activeDirectory/forests/{id}/protectingJobs` endpoint
    gets protecting jobs of the Active Directory forest that has the specified `id`. A protecting job is
    a backup job that backs up domain controllers of the forest in a way that meets the SLA requirements
    of the forest. The response groups the domain controllers by job.<p>A job that includes a domain
    controller but does not meet the SLA requirements is not a protecting job, and the response does not
    contain this job. To get the protection status of each domain controller, run the [Get Microsoft
    Active Directory Forest](Inventory-Browser#operation/GetActiveDirectoryForest) request.</p><p>Veeam
    Backup & Replication gets job names and domain controller details (`fqdn`, `site` and `platform`)
    each time you run the request.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActiveDirectoryForestProtectingJobsModel | Error]
    """

    kwargs = _get_kwargs(
        id=id,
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
    x_api_version: str = "1.3-rev3",
) -> ActiveDirectoryForestProtectingJobsModel | Error | None:
    """Get Microsoft Active Directory Forest Protecting Jobs

     The HTTP GET request to the `/api/v1/inventory/activeDirectory/forests/{id}/protectingJobs` endpoint
    gets protecting jobs of the Active Directory forest that has the specified `id`. A protecting job is
    a backup job that backs up domain controllers of the forest in a way that meets the SLA requirements
    of the forest. The response groups the domain controllers by job.<p>A job that includes a domain
    controller but does not meet the SLA requirements is not a protecting job, and the response does not
    contain this job. To get the protection status of each domain controller, run the [Get Microsoft
    Active Directory Forest](Inventory-Browser#operation/GetActiveDirectoryForest) request.</p><p>Veeam
    Backup & Replication gets job names and domain controller details (`fqdn`, `site` and `platform`)
    each time you run the request.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActiveDirectoryForestProtectingJobsModel | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> Response[ActiveDirectoryForestProtectingJobsModel | Error]:
    """Get Microsoft Active Directory Forest Protecting Jobs

     The HTTP GET request to the `/api/v1/inventory/activeDirectory/forests/{id}/protectingJobs` endpoint
    gets protecting jobs of the Active Directory forest that has the specified `id`. A protecting job is
    a backup job that backs up domain controllers of the forest in a way that meets the SLA requirements
    of the forest. The response groups the domain controllers by job.<p>A job that includes a domain
    controller but does not meet the SLA requirements is not a protecting job, and the response does not
    contain this job. To get the protection status of each domain controller, run the [Get Microsoft
    Active Directory Forest](Inventory-Browser#operation/GetActiveDirectoryForest) request.</p><p>Veeam
    Backup & Replication gets job names and domain controller details (`fqdn`, `site` and `platform`)
    each time you run the request.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ActiveDirectoryForestProtectingJobsModel | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> ActiveDirectoryForestProtectingJobsModel | Error | None:
    """Get Microsoft Active Directory Forest Protecting Jobs

     The HTTP GET request to the `/api/v1/inventory/activeDirectory/forests/{id}/protectingJobs` endpoint
    gets protecting jobs of the Active Directory forest that has the specified `id`. A protecting job is
    a backup job that backs up domain controllers of the forest in a way that meets the SLA requirements
    of the forest. The response groups the domain controllers by job.<p>A job that includes a domain
    controller but does not meet the SLA requirements is not a protecting job, and the response does not
    contain this job. To get the protection status of each domain controller, run the [Get Microsoft
    Active Directory Forest](Inventory-Browser#operation/GetActiveDirectoryForest) request.</p><p>Veeam
    Backup & Replication gets job names and domain controller details (`fqdn`, `site` and `platform`)
    each time you run the request.</p><p>**Available to**&#58; Backup Administrator.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ActiveDirectoryForestProtectingJobsModel | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            x_api_version=x_api_version,
        )
    ).parsed
