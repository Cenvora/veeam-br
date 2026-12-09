from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.node_exporter_settings_model import NodeExporterSettingsModel
from ...types import Response


def _get_kwargs(
    *,
    x_api_version: str = "1.3-rev2",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/generalOptions/nodeExporterSettings",
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Error | NodeExporterSettingsModel | None:
    if response.status_code == 200:
        response_200 = NodeExporterSettingsModel.from_dict(response.json())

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
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[Error | NodeExporterSettingsModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev2",
) -> Response[Error | NodeExporterSettingsModel]:
    """Get Node Exporter Settings

     The HTTP GET request to the `/api/v1/generalOptions/nodeExporterSettings` path allows you to get the
    node exporter settings. <p>**Available to**: Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev2'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NodeExporterSettingsModel]
    """

    kwargs = _get_kwargs(
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev2",
) -> Error | NodeExporterSettingsModel | None:
    """Get Node Exporter Settings

     The HTTP GET request to the `/api/v1/generalOptions/nodeExporterSettings` path allows you to get the
    node exporter settings. <p>**Available to**: Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev2'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NodeExporterSettingsModel
    """

    return sync_detailed(
        client=client,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev2",
) -> Response[Error | NodeExporterSettingsModel]:
    """Get Node Exporter Settings

     The HTTP GET request to the `/api/v1/generalOptions/nodeExporterSettings` path allows you to get the
    node exporter settings. <p>**Available to**: Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev2'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | NodeExporterSettingsModel]
    """

    kwargs = _get_kwargs(
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    x_api_version: str = "1.3-rev2",
) -> Error | NodeExporterSettingsModel | None:
    """Get Node Exporter Settings

     The HTTP GET request to the `/api/v1/generalOptions/nodeExporterSettings` path allows you to get the
    node exporter settings. <p>**Available to**: Backup Administrator.</p>

    Args:
        x_api_version (str):  Default: '1.3-rev2'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | NodeExporterSettingsModel
    """

    return (
        await asyncio_detailed(
            client=client,
            x_api_version=x_api_version,
        )
    ).parsed
