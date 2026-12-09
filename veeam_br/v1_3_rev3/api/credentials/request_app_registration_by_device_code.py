from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cloud_device_code_model import CloudDeviceCodeModel
from ...models.cloud_device_code_spec import CloudDeviceCodeSpec
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: CloudDeviceCodeSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/cloudCredentials/appRegistration",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CloudDeviceCodeModel | Error | None:
    if response.status_code == 201:
        response_201 = CloudDeviceCodeModel.from_dict(response.json())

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
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[CloudDeviceCodeModel | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CloudDeviceCodeSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[CloudDeviceCodeModel | Error]:
    """Get Microsoft Entra ID Verification Code

     The HTTP POST request to the `/api/v1/cloudCredentials/appRegistration` endpoint gets a single-use
    verification code required to register a new Microsoft Entra ID application.<p>The next steps depend
    on the credentials type&#58;<ul> <li>For `AzureCompute`, complete the sign-in and run the [Register
    Microsoft Entra ID Application](Credentials#operation/FinishAppRegistrationByDeviceCode) request.
    Then specify the returned application details in the [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds) request.</li> <li>For `AzureStorageEntraId`,
    complete the sign-in and specify the code in the [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds) request with `creationMode` set to `NewAccount`.
    This credentials type does not require a separate application registration
    request.</li></ul></p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (CloudDeviceCodeSpec): Verification code settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloudDeviceCodeModel | Error]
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
    body: CloudDeviceCodeSpec,
    x_api_version: str = "1.3-rev3",
) -> CloudDeviceCodeModel | Error | None:
    """Get Microsoft Entra ID Verification Code

     The HTTP POST request to the `/api/v1/cloudCredentials/appRegistration` endpoint gets a single-use
    verification code required to register a new Microsoft Entra ID application.<p>The next steps depend
    on the credentials type&#58;<ul> <li>For `AzureCompute`, complete the sign-in and run the [Register
    Microsoft Entra ID Application](Credentials#operation/FinishAppRegistrationByDeviceCode) request.
    Then specify the returned application details in the [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds) request.</li> <li>For `AzureStorageEntraId`,
    complete the sign-in and specify the code in the [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds) request with `creationMode` set to `NewAccount`.
    This credentials type does not require a separate application registration
    request.</li></ul></p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (CloudDeviceCodeSpec): Verification code settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloudDeviceCodeModel | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CloudDeviceCodeSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[CloudDeviceCodeModel | Error]:
    """Get Microsoft Entra ID Verification Code

     The HTTP POST request to the `/api/v1/cloudCredentials/appRegistration` endpoint gets a single-use
    verification code required to register a new Microsoft Entra ID application.<p>The next steps depend
    on the credentials type&#58;<ul> <li>For `AzureCompute`, complete the sign-in and run the [Register
    Microsoft Entra ID Application](Credentials#operation/FinishAppRegistrationByDeviceCode) request.
    Then specify the returned application details in the [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds) request.</li> <li>For `AzureStorageEntraId`,
    complete the sign-in and specify the code in the [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds) request with `creationMode` set to `NewAccount`.
    This credentials type does not require a separate application registration
    request.</li></ul></p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (CloudDeviceCodeSpec): Verification code settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CloudDeviceCodeModel | Error]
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
    body: CloudDeviceCodeSpec,
    x_api_version: str = "1.3-rev3",
) -> CloudDeviceCodeModel | Error | None:
    """Get Microsoft Entra ID Verification Code

     The HTTP POST request to the `/api/v1/cloudCredentials/appRegistration` endpoint gets a single-use
    verification code required to register a new Microsoft Entra ID application.<p>The next steps depend
    on the credentials type&#58;<ul> <li>For `AzureCompute`, complete the sign-in and run the [Register
    Microsoft Entra ID Application](Credentials#operation/FinishAppRegistrationByDeviceCode) request.
    Then specify the returned application details in the [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds) request.</li> <li>For `AzureStorageEntraId`,
    complete the sign-in and specify the code in the [Add Cloud Credentials
    Record](Credentials#operation/CreateCloudCreds) request with `creationMode` set to `NewAccount`.
    This credentials type does not require a separate application registration
    request.</li></ul></p><p>**Available to**&#58; Backup Administrator, Security Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (CloudDeviceCodeSpec): Verification code settings.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CloudDeviceCodeModel | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
