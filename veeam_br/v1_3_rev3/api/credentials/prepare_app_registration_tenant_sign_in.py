from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.app_registration_tenant_sign_in_model import (
    AppRegistrationTenantSignInModel,
)
from ...models.error import Error
from ...types import UNSET, Response


def _get_kwargs(
    verification_code: str,
    *,
    tenant_id: str,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["tenantId"] = tenant_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/cloudCredentials/appRegistration/{verification_code}/tenantSignIn".format(
            verification_code=quote(str(verification_code), safe=""),
        ),
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AppRegistrationTenantSignInModel | Error | None:
    if response.status_code == 200:
        response_200 = AppRegistrationTenantSignInModel.from_dict(response.json())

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
) -> Response[AppRegistrationTenantSignInModel | Error]:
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
    tenant_id: str,
    x_api_version: str = "1.3-rev3",
) -> Response[AppRegistrationTenantSignInModel | Error]:
    """Check Microsoft Entra ID Tenant Sign-In Requirements

     The HTTP POST request to the
    `/api/v1/cloudCredentials/appRegistration/{verificationCode}/tenantSignIn` endpoint checks whether
    the Microsoft Entra ID tenant specified by `tenantId` requires an interactive sign-in, for example,
    because multi-factor authentication is enforced for the tenant. Run this request after you select a
    tenant from the response of the [Get Microsoft Entra ID Tenants Available for App
    Registration](Credentials#operation/GetAppRegistrationTenantsByDeviceCode) request, and before you
    run a request that uses `verificationCode` with this tenant, such as [Register Microsoft Entra ID
    Application](Credentials#operation/FinishAppRegistrationByDeviceCode) or [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds).<p>If the response contains `interactionRequired`
    set to `false`, run the next request with the original `verificationCode`. If `interactionRequired`
    is set to `true`, the response also contains a new `deviceCode`. Complete the sign-in with the new
    code, then run this request again with the new verification code instead of the original one. A
    tenant can require a separate interactive sign-in for Microsoft Graph and for Azure Resource
    Manager, so you may need to repeat the check. When the response contains `interactionRequired` set
    to `false`, run the request that uses the verification code with the last obtained
    code.</p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        verification_code (str):
        tenant_id (str):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppRegistrationTenantSignInModel | Error]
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
    tenant_id: str,
    x_api_version: str = "1.3-rev3",
) -> AppRegistrationTenantSignInModel | Error | None:
    """Check Microsoft Entra ID Tenant Sign-In Requirements

     The HTTP POST request to the
    `/api/v1/cloudCredentials/appRegistration/{verificationCode}/tenantSignIn` endpoint checks whether
    the Microsoft Entra ID tenant specified by `tenantId` requires an interactive sign-in, for example,
    because multi-factor authentication is enforced for the tenant. Run this request after you select a
    tenant from the response of the [Get Microsoft Entra ID Tenants Available for App
    Registration](Credentials#operation/GetAppRegistrationTenantsByDeviceCode) request, and before you
    run a request that uses `verificationCode` with this tenant, such as [Register Microsoft Entra ID
    Application](Credentials#operation/FinishAppRegistrationByDeviceCode) or [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds).<p>If the response contains `interactionRequired`
    set to `false`, run the next request with the original `verificationCode`. If `interactionRequired`
    is set to `true`, the response also contains a new `deviceCode`. Complete the sign-in with the new
    code, then run this request again with the new verification code instead of the original one. A
    tenant can require a separate interactive sign-in for Microsoft Graph and for Azure Resource
    Manager, so you may need to repeat the check. When the response contains `interactionRequired` set
    to `false`, run the request that uses the verification code with the last obtained
    code.</p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        verification_code (str):
        tenant_id (str):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppRegistrationTenantSignInModel | Error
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
    tenant_id: str,
    x_api_version: str = "1.3-rev3",
) -> Response[AppRegistrationTenantSignInModel | Error]:
    """Check Microsoft Entra ID Tenant Sign-In Requirements

     The HTTP POST request to the
    `/api/v1/cloudCredentials/appRegistration/{verificationCode}/tenantSignIn` endpoint checks whether
    the Microsoft Entra ID tenant specified by `tenantId` requires an interactive sign-in, for example,
    because multi-factor authentication is enforced for the tenant. Run this request after you select a
    tenant from the response of the [Get Microsoft Entra ID Tenants Available for App
    Registration](Credentials#operation/GetAppRegistrationTenantsByDeviceCode) request, and before you
    run a request that uses `verificationCode` with this tenant, such as [Register Microsoft Entra ID
    Application](Credentials#operation/FinishAppRegistrationByDeviceCode) or [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds).<p>If the response contains `interactionRequired`
    set to `false`, run the next request with the original `verificationCode`. If `interactionRequired`
    is set to `true`, the response also contains a new `deviceCode`. Complete the sign-in with the new
    code, then run this request again with the new verification code instead of the original one. A
    tenant can require a separate interactive sign-in for Microsoft Graph and for Azure Resource
    Manager, so you may need to repeat the check. When the response contains `interactionRequired` set
    to `false`, run the request that uses the verification code with the last obtained
    code.</p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        verification_code (str):
        tenant_id (str):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppRegistrationTenantSignInModel | Error]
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
    tenant_id: str,
    x_api_version: str = "1.3-rev3",
) -> AppRegistrationTenantSignInModel | Error | None:
    """Check Microsoft Entra ID Tenant Sign-In Requirements

     The HTTP POST request to the
    `/api/v1/cloudCredentials/appRegistration/{verificationCode}/tenantSignIn` endpoint checks whether
    the Microsoft Entra ID tenant specified by `tenantId` requires an interactive sign-in, for example,
    because multi-factor authentication is enforced for the tenant. Run this request after you select a
    tenant from the response of the [Get Microsoft Entra ID Tenants Available for App
    Registration](Credentials#operation/GetAppRegistrationTenantsByDeviceCode) request, and before you
    run a request that uses `verificationCode` with this tenant, such as [Register Microsoft Entra ID
    Application](Credentials#operation/FinishAppRegistrationByDeviceCode) or [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds).<p>If the response contains `interactionRequired`
    set to `false`, run the next request with the original `verificationCode`. If `interactionRequired`
    is set to `true`, the response also contains a new `deviceCode`. Complete the sign-in with the new
    code, then run this request again with the new verification code instead of the original one. A
    tenant can require a separate interactive sign-in for Microsoft Graph and for Azure Resource
    Manager, so you may need to repeat the check. When the response contains `interactionRequired` set
    to `false`, run the request that uses the verification code with the last obtained
    code.</p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        verification_code (str):
        tenant_id (str):
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppRegistrationTenantSignInModel | Error
    """

    return (
        await asyncio_detailed(
            verification_code=verification_code,
            client=client,
            tenant_id=tenant_id,
            x_api_version=x_api_version,
        )
    ).parsed
