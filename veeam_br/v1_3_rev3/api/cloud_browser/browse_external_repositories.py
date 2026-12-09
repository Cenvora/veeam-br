from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.external_repository_browser_model import ExternalRepositoryBrowserModel
from ...models.external_repository_browser_spec import ExternalRepositoryBrowserSpec
from ...types import Response


def _get_kwargs(
    *,
    body: ExternalRepositoryBrowserSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/cloudBrowser/externalRepositories",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ExternalRepositoryBrowserModel | None:
    if response.status_code == 200:
        response_200 = ExternalRepositoryBrowserModel.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = Error.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Error | ExternalRepositoryBrowserModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ExternalRepositoryBrowserSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ExternalRepositoryBrowserModel]:
    r"""Get External Repository Folders

     The HTTP POST request to the `/api/v1/cloudBrowser/externalRepositories` endpoint gets the storage
    folders that can be added as external repositories, together with the owner and the encryption
    detected on each folder.<p>**Available to**&#58; Backup Administrator.</p><div
    class=\"note\"><strong>NOTE</strong><br>Unlike the `/api/v1/cloudBrowser` endpoint, this endpoint
    does not return every folder in the bucket or container. It returns only folders that already
    contain Veeam Backup for AWS, Microsoft Azure or Google Cloud repository data, that is, folders that
    the [Add External Repository](External-Repositories#operation/CreateExternalRepository) request
    accepts. To create such a folder, run the [Create New External Repository Folder](Cloud-
    Browser#operation/CreateNewExternalRepositoryFolder) request.</div><div
    class=\"note\"><strong>NOTE</strong><br>Veeam Backup & Replication requests the owner and encryption
    details from the storage provider separately for every folder, so the response time grows with the
    number of folders in the bucket or container. If the details of an individual folder cannot be
    obtained, the folder is still returned and the corresponding property is omitted.</div>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ExternalRepositoryBrowserSpec): Settings for browsing storage folders that can be
            added as external repositories.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ExternalRepositoryBrowserModel]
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
    body: ExternalRepositoryBrowserSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | ExternalRepositoryBrowserModel | None:
    r"""Get External Repository Folders

     The HTTP POST request to the `/api/v1/cloudBrowser/externalRepositories` endpoint gets the storage
    folders that can be added as external repositories, together with the owner and the encryption
    detected on each folder.<p>**Available to**&#58; Backup Administrator.</p><div
    class=\"note\"><strong>NOTE</strong><br>Unlike the `/api/v1/cloudBrowser` endpoint, this endpoint
    does not return every folder in the bucket or container. It returns only folders that already
    contain Veeam Backup for AWS, Microsoft Azure or Google Cloud repository data, that is, folders that
    the [Add External Repository](External-Repositories#operation/CreateExternalRepository) request
    accepts. To create such a folder, run the [Create New External Repository Folder](Cloud-
    Browser#operation/CreateNewExternalRepositoryFolder) request.</div><div
    class=\"note\"><strong>NOTE</strong><br>Veeam Backup & Replication requests the owner and encryption
    details from the storage provider separately for every folder, so the response time grows with the
    number of folders in the bucket or container. If the details of an individual folder cannot be
    obtained, the folder is still returned and the corresponding property is omitted.</div>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ExternalRepositoryBrowserSpec): Settings for browsing storage folders that can be
            added as external repositories.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ExternalRepositoryBrowserModel
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ExternalRepositoryBrowserSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ExternalRepositoryBrowserModel]:
    r"""Get External Repository Folders

     The HTTP POST request to the `/api/v1/cloudBrowser/externalRepositories` endpoint gets the storage
    folders that can be added as external repositories, together with the owner and the encryption
    detected on each folder.<p>**Available to**&#58; Backup Administrator.</p><div
    class=\"note\"><strong>NOTE</strong><br>Unlike the `/api/v1/cloudBrowser` endpoint, this endpoint
    does not return every folder in the bucket or container. It returns only folders that already
    contain Veeam Backup for AWS, Microsoft Azure or Google Cloud repository data, that is, folders that
    the [Add External Repository](External-Repositories#operation/CreateExternalRepository) request
    accepts. To create such a folder, run the [Create New External Repository Folder](Cloud-
    Browser#operation/CreateNewExternalRepositoryFolder) request.</div><div
    class=\"note\"><strong>NOTE</strong><br>Veeam Backup & Replication requests the owner and encryption
    details from the storage provider separately for every folder, so the response time grows with the
    number of folders in the bucket or container. If the details of an individual folder cannot be
    obtained, the folder is still returned and the corresponding property is omitted.</div>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ExternalRepositoryBrowserSpec): Settings for browsing storage folders that can be
            added as external repositories.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ExternalRepositoryBrowserModel]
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
    body: ExternalRepositoryBrowserSpec,
    x_api_version: str = "1.3-rev3",
) -> Error | ExternalRepositoryBrowserModel | None:
    r"""Get External Repository Folders

     The HTTP POST request to the `/api/v1/cloudBrowser/externalRepositories` endpoint gets the storage
    folders that can be added as external repositories, together with the owner and the encryption
    detected on each folder.<p>**Available to**&#58; Backup Administrator.</p><div
    class=\"note\"><strong>NOTE</strong><br>Unlike the `/api/v1/cloudBrowser` endpoint, this endpoint
    does not return every folder in the bucket or container. It returns only folders that already
    contain Veeam Backup for AWS, Microsoft Azure or Google Cloud repository data, that is, folders that
    the [Add External Repository](External-Repositories#operation/CreateExternalRepository) request
    accepts. To create such a folder, run the [Create New External Repository Folder](Cloud-
    Browser#operation/CreateNewExternalRepositoryFolder) request.</div><div
    class=\"note\"><strong>NOTE</strong><br>Veeam Backup & Replication requests the owner and encryption
    details from the storage provider separately for every folder, so the response time grows with the
    number of folders in the bucket or container. If the details of an individual folder cannot be
    obtained, the folder is still returned and the corresponding property is omitted.</div>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ExternalRepositoryBrowserSpec): Settings for browsing storage folders that can be
            added as external repositories.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ExternalRepositoryBrowserModel
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
