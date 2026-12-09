from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.empty_success_response import EmptySuccessResponse
from ...models.error import Error
from ...models.external_repository_new_folder_spec import ExternalRepositoryNewFolderSpec
from ...types import Response


def _get_kwargs(
    *,
    body: ExternalRepositoryNewFolderSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/cloudBrowser/externalRepositories/newFolder",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> EmptySuccessResponse | Error | None:
    if response.status_code == 201:
        response_201 = EmptySuccessResponse.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[EmptySuccessResponse | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ExternalRepositoryNewFolderSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[EmptySuccessResponse | Error]:
    r"""Create New External Repository Folder

     The HTTP POST request to the `/api/v1/cloudBrowser/externalRepositories/newFolder` endpoint creates
    a folder that holds Veeam Backup for AWS, Microsoft Azure or Google Cloud repository data, so that
    the folder can then be added as an external repository.<p>**Available to**&#58; Backup
    Administrator.</p><div class=\"note\"><strong>NOTE</strong><br>The REST API does not create buckets
    or containers. You can create a folder only in an existing bucket or container.</div><div
    class=\"note\"><strong>NOTE</strong><br>Unlike the [Create New Cloud Storage Folder](Cloud-
    Browser#operation/CreateNewCloudFolder) request, which creates a plain storage folder, this endpoint
    also writes repository data to the folder, so that the folder is shown when you browse external
    repository folders. The [Add External Repository](External-
    Repositories#operation/CreateExternalRepository) request does not require this data.</div><div
    class=\"note\"><strong>NOTE</strong><br>Specify `repositoryType` if the folder is for an archive
    repository (`AmazonS3GlacierExternal`, `AzureArchiveStorageExternal` or
    `GoogleArchiveStorageExternal`). The repository data then has the archive storage class, so that the
    backup appliance can create an archive repository in the folder. The repository type must apply to
    `serviceType`. If `repositoryType` is omitted, the folder is for a standard repository. For the
    `AmazonS3GlacierExternal` repository type, you can also specify `storageClass` (`S3Glacier` or
    `S3GlacierDeepArchive`). If you omit `storageClass`, Veeam Backup & Replication uses `S3Glacier`. Do
    not specify `storageClass` for other repository types.</div>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ExternalRepositoryNewFolderSpec): Settings for creating a folder that holds Veeam
            Backup for AWS, Microsoft Azure or Google Cloud repository data.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EmptySuccessResponse | Error]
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
    body: ExternalRepositoryNewFolderSpec,
    x_api_version: str = "1.3-rev3",
) -> EmptySuccessResponse | Error | None:
    r"""Create New External Repository Folder

     The HTTP POST request to the `/api/v1/cloudBrowser/externalRepositories/newFolder` endpoint creates
    a folder that holds Veeam Backup for AWS, Microsoft Azure or Google Cloud repository data, so that
    the folder can then be added as an external repository.<p>**Available to**&#58; Backup
    Administrator.</p><div class=\"note\"><strong>NOTE</strong><br>The REST API does not create buckets
    or containers. You can create a folder only in an existing bucket or container.</div><div
    class=\"note\"><strong>NOTE</strong><br>Unlike the [Create New Cloud Storage Folder](Cloud-
    Browser#operation/CreateNewCloudFolder) request, which creates a plain storage folder, this endpoint
    also writes repository data to the folder, so that the folder is shown when you browse external
    repository folders. The [Add External Repository](External-
    Repositories#operation/CreateExternalRepository) request does not require this data.</div><div
    class=\"note\"><strong>NOTE</strong><br>Specify `repositoryType` if the folder is for an archive
    repository (`AmazonS3GlacierExternal`, `AzureArchiveStorageExternal` or
    `GoogleArchiveStorageExternal`). The repository data then has the archive storage class, so that the
    backup appliance can create an archive repository in the folder. The repository type must apply to
    `serviceType`. If `repositoryType` is omitted, the folder is for a standard repository. For the
    `AmazonS3GlacierExternal` repository type, you can also specify `storageClass` (`S3Glacier` or
    `S3GlacierDeepArchive`). If you omit `storageClass`, Veeam Backup & Replication uses `S3Glacier`. Do
    not specify `storageClass` for other repository types.</div>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ExternalRepositoryNewFolderSpec): Settings for creating a folder that holds Veeam
            Backup for AWS, Microsoft Azure or Google Cloud repository data.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EmptySuccessResponse | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ExternalRepositoryNewFolderSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[EmptySuccessResponse | Error]:
    r"""Create New External Repository Folder

     The HTTP POST request to the `/api/v1/cloudBrowser/externalRepositories/newFolder` endpoint creates
    a folder that holds Veeam Backup for AWS, Microsoft Azure or Google Cloud repository data, so that
    the folder can then be added as an external repository.<p>**Available to**&#58; Backup
    Administrator.</p><div class=\"note\"><strong>NOTE</strong><br>The REST API does not create buckets
    or containers. You can create a folder only in an existing bucket or container.</div><div
    class=\"note\"><strong>NOTE</strong><br>Unlike the [Create New Cloud Storage Folder](Cloud-
    Browser#operation/CreateNewCloudFolder) request, which creates a plain storage folder, this endpoint
    also writes repository data to the folder, so that the folder is shown when you browse external
    repository folders. The [Add External Repository](External-
    Repositories#operation/CreateExternalRepository) request does not require this data.</div><div
    class=\"note\"><strong>NOTE</strong><br>Specify `repositoryType` if the folder is for an archive
    repository (`AmazonS3GlacierExternal`, `AzureArchiveStorageExternal` or
    `GoogleArchiveStorageExternal`). The repository data then has the archive storage class, so that the
    backup appliance can create an archive repository in the folder. The repository type must apply to
    `serviceType`. If `repositoryType` is omitted, the folder is for a standard repository. For the
    `AmazonS3GlacierExternal` repository type, you can also specify `storageClass` (`S3Glacier` or
    `S3GlacierDeepArchive`). If you omit `storageClass`, Veeam Backup & Replication uses `S3Glacier`. Do
    not specify `storageClass` for other repository types.</div>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ExternalRepositoryNewFolderSpec): Settings for creating a folder that holds Veeam
            Backup for AWS, Microsoft Azure or Google Cloud repository data.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[EmptySuccessResponse | Error]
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
    body: ExternalRepositoryNewFolderSpec,
    x_api_version: str = "1.3-rev3",
) -> EmptySuccessResponse | Error | None:
    r"""Create New External Repository Folder

     The HTTP POST request to the `/api/v1/cloudBrowser/externalRepositories/newFolder` endpoint creates
    a folder that holds Veeam Backup for AWS, Microsoft Azure or Google Cloud repository data, so that
    the folder can then be added as an external repository.<p>**Available to**&#58; Backup
    Administrator.</p><div class=\"note\"><strong>NOTE</strong><br>The REST API does not create buckets
    or containers. You can create a folder only in an existing bucket or container.</div><div
    class=\"note\"><strong>NOTE</strong><br>Unlike the [Create New Cloud Storage Folder](Cloud-
    Browser#operation/CreateNewCloudFolder) request, which creates a plain storage folder, this endpoint
    also writes repository data to the folder, so that the folder is shown when you browse external
    repository folders. The [Add External Repository](External-
    Repositories#operation/CreateExternalRepository) request does not require this data.</div><div
    class=\"note\"><strong>NOTE</strong><br>Specify `repositoryType` if the folder is for an archive
    repository (`AmazonS3GlacierExternal`, `AzureArchiveStorageExternal` or
    `GoogleArchiveStorageExternal`). The repository data then has the archive storage class, so that the
    backup appliance can create an archive repository in the folder. The repository type must apply to
    `serviceType`. If `repositoryType` is omitted, the folder is for a standard repository. For the
    `AmazonS3GlacierExternal` repository type, you can also specify `storageClass` (`S3Glacier` or
    `S3GlacierDeepArchive`). If you omit `storageClass`, Veeam Backup & Replication uses `S3Glacier`. Do
    not specify `storageClass` for other repository types.</div>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ExternalRepositoryNewFolderSpec): Settings for creating a folder that holds Veeam
            Backup for AWS, Microsoft Azure or Google Cloud repository data.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        EmptySuccessResponse | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
