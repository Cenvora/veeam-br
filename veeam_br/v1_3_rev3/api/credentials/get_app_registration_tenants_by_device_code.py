from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.app_registration_tenants_result import AppRegistrationTenantsResult
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    verification_code: str,
    *,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/cloudCredentials/appRegistration/{verification_code}/tenants".format(
            verification_code=quote(str(verification_code), safe=""),
        ),
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AppRegistrationTenantsResult | Error | None:
    if response.status_code == 200:
        response_200 = AppRegistrationTenantsResult.from_dict(response.json())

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
) -> Response[AppRegistrationTenantsResult | Error]:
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
    x_api_version: str = "1.3-rev3",
) -> Response[AppRegistrationTenantsResult | Error]:
    """Get Microsoft Entra ID Tenants Available for App Registration

     The HTTP GET request to the `/api/v1/cloudCredentials/appRegistration/{verificationCode}/tenants`
    endpoint gets Microsoft Entra ID tenants available to the user who signed in with the specified
    `verificationCode`.<p>The request supports verification codes obtained for both Microsoft Azure
    compute accounts and Microsoft Azure storage accounts (Entra ID). For a compute account, specify one
    of the returned tenant IDs in the [Register Microsoft Entra ID
    Application](Credentials#operation/FinishAppRegistrationByDeviceCode) request. For a storage
    account, specify the tenant ID in the `tenantId` property of the [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds) request.</p><p>**Available to**&#58; Backup
    Administrator, Security Administrator.</p>

    Args:
        verification_code (str):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppRegistrationTenantsResult | Error]
    """

    kwargs = _get_kwargs(
        verification_code=verification_code,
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
    x_api_version: str = "1.3-rev3",
) -> AppRegistrationTenantsResult | Error | None:
    """Get Microsoft Entra ID Tenants Available for App Registration

     The HTTP GET request to the `/api/v1/cloudCredentials/appRegistration/{verificationCode}/tenants`
    endpoint gets Microsoft Entra ID tenants available to the user who signed in with the specified
    `verificationCode`.<p>The request supports verification codes obtained for both Microsoft Azure
    compute accounts and Microsoft Azure storage accounts (Entra ID). For a compute account, specify one
    of the returned tenant IDs in the [Register Microsoft Entra ID
    Application](Credentials#operation/FinishAppRegistrationByDeviceCode) request. For a storage
    account, specify the tenant ID in the `tenantId` property of the [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds) request.</p><p>**Available to**&#58; Backup
    Administrator, Security Administrator.</p>

    Args:
        verification_code (str):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppRegistrationTenantsResult | Error
    """

    return sync_detailed(
        verification_code=verification_code,
        client=client,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    verification_code: str,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> Response[AppRegistrationTenantsResult | Error]:
    """Get Microsoft Entra ID Tenants Available for App Registration

     The HTTP GET request to the `/api/v1/cloudCredentials/appRegistration/{verificationCode}/tenants`
    endpoint gets Microsoft Entra ID tenants available to the user who signed in with the specified
    `verificationCode`.<p>The request supports verification codes obtained for both Microsoft Azure
    compute accounts and Microsoft Azure storage accounts (Entra ID). For a compute account, specify one
    of the returned tenant IDs in the [Register Microsoft Entra ID
    Application](Credentials#operation/FinishAppRegistrationByDeviceCode) request. For a storage
    account, specify the tenant ID in the `tenantId` property of the [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds) request.</p><p>**Available to**&#58; Backup
    Administrator, Security Administrator.</p>

    Args:
        verification_code (str):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppRegistrationTenantsResult | Error]
    """

    kwargs = _get_kwargs(
        verification_code=verification_code,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    verification_code: str,
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev3",
) -> AppRegistrationTenantsResult | Error | None:
    """Get Microsoft Entra ID Tenants Available for App Registration

     The HTTP GET request to the `/api/v1/cloudCredentials/appRegistration/{verificationCode}/tenants`
    endpoint gets Microsoft Entra ID tenants available to the user who signed in with the specified
    `verificationCode`.<p>The request supports verification codes obtained for both Microsoft Azure
    compute accounts and Microsoft Azure storage accounts (Entra ID). For a compute account, specify one
    of the returned tenant IDs in the [Register Microsoft Entra ID
    Application](Credentials#operation/FinishAppRegistrationByDeviceCode) request. For a storage
    account, specify the tenant ID in the `tenantId` property of the [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds) request.</p><p>**Available to**&#58; Backup
    Administrator, Security Administrator.</p>

    Args:
        verification_code (str):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppRegistrationTenantsResult | Error
    """

    return (
        await asyncio_detailed(
            verification_code=verification_code,
            client=client,
            x_api_version=x_api_version,
        )
    ).parsed
