from http import HTTPStatus
from typing import Any
from urllib.parse import quote
from uuid import UUID

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.agent_recovery_appliance_driver_files_spec import (
    AgentRecoveryApplianceDriverFilesSpec,
)
from ...models.agent_recovery_appliance_driver_upload_result import (
    AgentRecoveryApplianceDriverUploadResult,
)
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    id: UUID,
    *,
    body: AgentRecoveryApplianceDriverFilesSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/agents/recoveryAppliances/{id}/drivers/files".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AgentRecoveryApplianceDriverUploadResult | Error | None:
    if response.status_code == 200:
        response_200 = AgentRecoveryApplianceDriverUploadResult.from_dict(
            response.json()
        )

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

    if response.status_code == 410:
        response_410 = Error.from_dict(response.json())

        return response_410

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AgentRecoveryApplianceDriverUploadResult | Error]:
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
    body: AgentRecoveryApplianceDriverFilesSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[AgentRecoveryApplianceDriverUploadResult | Error]:
    """Upload Agent Recovery Appliance Driver Files

     The HTTP POST request to the `/api/v1/agents/recoveryAppliances/{id}/drivers/files` endpoint uploads
    device driver files that are not packed into an archive to the backup server for the agent recovery
    appliance that has the specified `id`. Send the files as `multipart/form-data`. The files must
    include exactly one `.inf` file together with the files it references. Veeam Backup & Replication
    treats each file name as a relative path within the package, so subdirectories are preserved. Veeam
    Backup & Replication stages the uploaded files on the backup server, so that you can install the
    package on the appliance later. The response contains the `uploadId` that identifies the staged
    package.<p>**Available to**&#58; Backup Administrator, Restore Operator. Also available to custom
    roles that have restore permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (AgentRecoveryApplianceDriverFilesSpec): Device driver files to upload to an agent
            recovery appliance. The files are not packed into an archive.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRecoveryApplianceDriverUploadResult | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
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
    body: AgentRecoveryApplianceDriverFilesSpec,
    x_api_version: str = "1.3-rev3",
) -> AgentRecoveryApplianceDriverUploadResult | Error | None:
    """Upload Agent Recovery Appliance Driver Files

     The HTTP POST request to the `/api/v1/agents/recoveryAppliances/{id}/drivers/files` endpoint uploads
    device driver files that are not packed into an archive to the backup server for the agent recovery
    appliance that has the specified `id`. Send the files as `multipart/form-data`. The files must
    include exactly one `.inf` file together with the files it references. Veeam Backup & Replication
    treats each file name as a relative path within the package, so subdirectories are preserved. Veeam
    Backup & Replication stages the uploaded files on the backup server, so that you can install the
    package on the appliance later. The response contains the `uploadId` that identifies the staged
    package.<p>**Available to**&#58; Backup Administrator, Restore Operator. Also available to custom
    roles that have restore permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (AgentRecoveryApplianceDriverFilesSpec): Device driver files to upload to an agent
            recovery appliance. The files are not packed into an archive.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRecoveryApplianceDriverUploadResult | Error
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AgentRecoveryApplianceDriverFilesSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[AgentRecoveryApplianceDriverUploadResult | Error]:
    """Upload Agent Recovery Appliance Driver Files

     The HTTP POST request to the `/api/v1/agents/recoveryAppliances/{id}/drivers/files` endpoint uploads
    device driver files that are not packed into an archive to the backup server for the agent recovery
    appliance that has the specified `id`. Send the files as `multipart/form-data`. The files must
    include exactly one `.inf` file together with the files it references. Veeam Backup & Replication
    treats each file name as a relative path within the package, so subdirectories are preserved. Veeam
    Backup & Replication stages the uploaded files on the backup server, so that you can install the
    package on the appliance later. The response contains the `uploadId` that identifies the staged
    package.<p>**Available to**&#58; Backup Administrator, Restore Operator. Also available to custom
    roles that have restore permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (AgentRecoveryApplianceDriverFilesSpec): Device driver files to upload to an agent
            recovery appliance. The files are not packed into an archive.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AgentRecoveryApplianceDriverUploadResult | Error]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: UUID,
    *,
    client: AuthenticatedClient | Client,
    body: AgentRecoveryApplianceDriverFilesSpec,
    x_api_version: str = "1.3-rev3",
) -> AgentRecoveryApplianceDriverUploadResult | Error | None:
    """Upload Agent Recovery Appliance Driver Files

     The HTTP POST request to the `/api/v1/agents/recoveryAppliances/{id}/drivers/files` endpoint uploads
    device driver files that are not packed into an archive to the backup server for the agent recovery
    appliance that has the specified `id`. Send the files as `multipart/form-data`. The files must
    include exactly one `.inf` file together with the files it references. Veeam Backup & Replication
    treats each file name as a relative path within the package, so subdirectories are preserved. Veeam
    Backup & Replication stages the uploaded files on the backup server, so that you can install the
    package on the appliance later. The response contains the `uploadId` that identifies the staged
    package.<p>**Available to**&#58; Backup Administrator, Restore Operator. Also available to custom
    roles that have restore permissions.</p>

    Args:
        id (UUID):
        x_api_version (str):  Default: '1.3-rev3'.
        body (AgentRecoveryApplianceDriverFilesSpec): Device driver files to upload to an agent
            recovery appliance. The files are not packed into an archive.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AgentRecoveryApplianceDriverUploadResult | Error
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
