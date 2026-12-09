from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.application_secret_model import ApplicationSecretModel
from ...models.application_secret_spec import ApplicationSecretSpec
from ...models.error import Error
from ...types import Response


def _get_kwargs(
    *,
    body: ApplicationSecretSpec,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/security/applications/self/secrets",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApplicationSecretModel | Error | None:
    if response.status_code == 200:
        response_200 = ApplicationSecretModel.from_dict(response.json())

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
) -> Response[ApplicationSecretModel | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ApplicationSecretSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[ApplicationSecretModel | Error]:
    r"""Set Own Application Secret

     The HTTP POST request to the `/api/v1/security/applications/self/secrets` endpoint sets a client
    secret for the application that sends the request. The application must be authorized with an access
    token obtained with the `client_credentials` grant type. If the application already has a secret,
    the new secret replaces it, and the previous secret stops working immediately.<div
    class=\"note\"><strong>NOTE</strong><br>The response contains the secret only once. You cannot get
    the secret later, so store it in a secure location.</div><p>**Available to**&#58; Registered
    applications.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ApplicationSecretSpec): Settings for a new application client secret.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationSecretModel | Error]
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
    body: ApplicationSecretSpec,
    x_api_version: str = "1.3-rev3",
) -> ApplicationSecretModel | Error | None:
    r"""Set Own Application Secret

     The HTTP POST request to the `/api/v1/security/applications/self/secrets` endpoint sets a client
    secret for the application that sends the request. The application must be authorized with an access
    token obtained with the `client_credentials` grant type. If the application already has a secret,
    the new secret replaces it, and the previous secret stops working immediately.<div
    class=\"note\"><strong>NOTE</strong><br>The response contains the secret only once. You cannot get
    the secret later, so store it in a secure location.</div><p>**Available to**&#58; Registered
    applications.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ApplicationSecretSpec): Settings for a new application client secret.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationSecretModel | Error
    """

    return sync_detailed(
        client=client,
        body=body,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ApplicationSecretSpec,
    x_api_version: str = "1.3-rev3",
) -> Response[ApplicationSecretModel | Error]:
    r"""Set Own Application Secret

     The HTTP POST request to the `/api/v1/security/applications/self/secrets` endpoint sets a client
    secret for the application that sends the request. The application must be authorized with an access
    token obtained with the `client_credentials` grant type. If the application already has a secret,
    the new secret replaces it, and the previous secret stops working immediately.<div
    class=\"note\"><strong>NOTE</strong><br>The response contains the secret only once. You cannot get
    the secret later, so store it in a secure location.</div><p>**Available to**&#58; Registered
    applications.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ApplicationSecretSpec): Settings for a new application client secret.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplicationSecretModel | Error]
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
    body: ApplicationSecretSpec,
    x_api_version: str = "1.3-rev3",
) -> ApplicationSecretModel | Error | None:
    r"""Set Own Application Secret

     The HTTP POST request to the `/api/v1/security/applications/self/secrets` endpoint sets a client
    secret for the application that sends the request. The application must be authorized with an access
    token obtained with the `client_credentials` grant type. If the application already has a secret,
    the new secret replaces it, and the previous secret stops working immediately.<div
    class=\"note\"><strong>NOTE</strong><br>The response contains the secret only once. You cannot get
    the secret later, so store it in a secure location.</div><p>**Available to**&#58; Registered
    applications.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev3'.
        body (ApplicationSecretSpec): Settings for a new application client secret.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplicationSecretModel | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            x_api_version=x_api_version,
        )
    ).parsed
