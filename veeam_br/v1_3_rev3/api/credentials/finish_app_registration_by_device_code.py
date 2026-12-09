from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cloud_native_application_model import CloudNativeApplicationModel
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    verification_code: str,
    *,
    tenant_id: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["tenantId"] = tenant_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/cloudCredentials/appRegistration/{verification_code}".format(
            verification_code=quote(str(verification_code), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CloudNativeApplicationModel | Error | None:
    if response.status_code == 201:
        response_201 = CloudNativeApplicationModel.from_dict(response.json())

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
) -> Response[CloudNativeApplicationModel | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    verification_code: str,
    *,
    client: AuthenticatedClient | Client,
    tenant_id: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[CloudNativeApplicationModel | Error]:
    """Register Microsoft Entra ID Application

     The HTTP POST request to the `/api/v1/cloudCredentials/appRegistration/{verificationCode}` endpoint
    registers a new Microsoft Entra ID application using the specified `verificationCode`.<p>The request
    supports only verification codes obtained for the `AzureCompute` credentials type. Microsoft Azure
    storage account (Entra ID) credentials do not require this request. For these credentials, complete
    the sign-in and run the [Add Cloud Credentials Record](Credentials#operation/CreateCloudCreds)
    request with the `AzureStorageEntraId` type, `creationMode` set to `NewAccount` and the obtained
    `verificationCode`.</p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        verification_code (str):
        tenant_id (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloudNativeApplicationModel | Error]
    """

    kwargs = _get_kwargs(
        verification_code=verification_code,
        tenant_id=tenant_id,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    verification_code: str,
    *,
    client: AuthenticatedClient | Client,
    tenant_id: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> CloudNativeApplicationModel | Error | None:
    """Register Microsoft Entra ID Application

     The HTTP POST request to the `/api/v1/cloudCredentials/appRegistration/{verificationCode}` endpoint
    registers a new Microsoft Entra ID application using the specified `verificationCode`.<p>The request
    supports only verification codes obtained for the `AzureCompute` credentials type. Microsoft Azure
    storage account (Entra ID) credentials do not require this request. For these credentials, complete
    the sign-in and run the [Add Cloud Credentials Record](Credentials#operation/CreateCloudCreds)
    request with the `AzureStorageEntraId` type, `creationMode` set to `NewAccount` and the obtained
    `verificationCode`.</p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        verification_code (str):
        tenant_id (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloudNativeApplicationModel | Error
    """

    return sync_detailed(
        verification_code=verification_code,
        client=client,
        tenant_id=tenant_id,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    verification_code: str,
    *,
    client: AuthenticatedClient | Client,
    tenant_id: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> Response[CloudNativeApplicationModel | Error]:
    """Register Microsoft Entra ID Application

     The HTTP POST request to the `/api/v1/cloudCredentials/appRegistration/{verificationCode}` endpoint
    registers a new Microsoft Entra ID application using the specified `verificationCode`.<p>The request
    supports only verification codes obtained for the `AzureCompute` credentials type. Microsoft Azure
    storage account (Entra ID) credentials do not require this request. For these credentials, complete
    the sign-in and run the [Add Cloud Credentials Record](Credentials#operation/CreateCloudCreds)
    request with the `AzureStorageEntraId` type, `creationMode` set to `NewAccount` and the obtained
    `verificationCode`.</p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        verification_code (str):
        tenant_id (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloudNativeApplicationModel | Error]
    """

    kwargs = _get_kwargs(
        verification_code=verification_code,
        tenant_id=tenant_id,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    verification_code: str,
    *,
    client: AuthenticatedClient | Client,
    tenant_id: str | Unset = UNSET,
    x_api_version: str = "1.3-rev3",
) -> CloudNativeApplicationModel | Error | None:
    """Register Microsoft Entra ID Application

     The HTTP POST request to the `/api/v1/cloudCredentials/appRegistration/{verificationCode}` endpoint
    registers a new Microsoft Entra ID application using the specified `verificationCode`.<p>The request
    supports only verification codes obtained for the `AzureCompute` credentials type. Microsoft Azure
    storage account (Entra ID) credentials do not require this request. For these credentials, complete
    the sign-in and run the [Add Cloud Credentials Record](Credentials#operation/CreateCloudCreds)
    request with the `AzureStorageEntraId` type, `creationMode` set to `NewAccount` and the obtained
    `verificationCode`.</p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        verification_code (str):
        tenant_id (str | Unset):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloudNativeApplicationModel | Error
    """

    return (
        await asyncio_detailed(
            verification_code=verification_code,
            client=client,
            tenant_id=tenant_id,
            x_api_version=x_api_version,
        )
    ).parsed
