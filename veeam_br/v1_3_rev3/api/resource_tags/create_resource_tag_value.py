from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error import Error
from ...models.resource_tag_value_model import ResourceTagValueModel
from ...models.resource_tag_value_spec import ResourceTagValueSpec
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: ResourceTagValueSpec,
    create_tag_definition: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["createTagDefinition"] = create_tag_definition

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/resourceTags/values",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Error | ResourceTagValueModel | None:
    if response.status_code == 200:
        response_200 = ResourceTagValueModel.from_dict(response.json())

        return response_200

    if response.status_code == 201:
        response_201 = ResourceTagValueModel.from_dict(response.json())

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
) -> Response[Error | ResourceTagValueModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ResourceTagValueSpec,
    create_tag_definition: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ResourceTagValueModel]:
    r"""Create Tag Value

     The HTTP POST request to the `/api/v1/resourceTags/values` endpoint creates a tag value. Specify the
    tag definition with the `key` or `resourceTagDefinitionId` property. By default, the tag definition
    must already exist. To create the definition with default settings if the key is new, set the
    `createTagDefinition` parameter to `true`. If the value already exists, the request returns the
    existing value.<div class=\"note\"><strong>NOTE</strong><br>In this version, you can create values
    only for system tags and the predefined Location tag. You can create values of system tags only on a
    backup server managed by Veeam Service Provider Console.</div><p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        create_tag_definition (bool | Unset):  Default: False.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagValueSpec): Tag value settings. Specify the tag definition with the `key`
            or `resourceTagDefinitionId` property.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResourceTagValueModel]
    """

    kwargs = _get_kwargs(
        body=body,
        create_tag_definition=create_tag_definition,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ResourceTagValueSpec,
    create_tag_definition: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> Error | ResourceTagValueModel | None:
    r"""Create Tag Value

     The HTTP POST request to the `/api/v1/resourceTags/values` endpoint creates a tag value. Specify the
    tag definition with the `key` or `resourceTagDefinitionId` property. By default, the tag definition
    must already exist. To create the definition with default settings if the key is new, set the
    `createTagDefinition` parameter to `true`. If the value already exists, the request returns the
    existing value.<div class=\"note\"><strong>NOTE</strong><br>In this version, you can create values
    only for system tags and the predefined Location tag. You can create values of system tags only on a
    backup server managed by Veeam Service Provider Console.</div><p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        create_tag_definition (bool | Unset):  Default: False.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagValueSpec): Tag value settings. Specify the tag definition with the `key`
            or `resourceTagDefinitionId` property.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResourceTagValueModel
    """

    return sync_detailed(
        client=client,
        body=body,
        create_tag_definition=create_tag_definition,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ResourceTagValueSpec,
    create_tag_definition: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> Response[Error | ResourceTagValueModel]:
    r"""Create Tag Value

     The HTTP POST request to the `/api/v1/resourceTags/values` endpoint creates a tag value. Specify the
    tag definition with the `key` or `resourceTagDefinitionId` property. By default, the tag definition
    must already exist. To create the definition with default settings if the key is new, set the
    `createTagDefinition` parameter to `true`. If the value already exists, the request returns the
    existing value.<div class=\"note\"><strong>NOTE</strong><br>In this version, you can create values
    only for system tags and the predefined Location tag. You can create values of system tags only on a
    backup server managed by Veeam Service Provider Console.</div><p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        create_tag_definition (bool | Unset):  Default: False.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagValueSpec): Tag value settings. Specify the tag definition with the `key`
            or `resourceTagDefinitionId` property.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Error | ResourceTagValueModel]
    """

    kwargs = _get_kwargs(
        body=body,
        create_tag_definition=create_tag_definition,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ResourceTagValueSpec,
    create_tag_definition: bool | Unset = False,
    x_api_version: str = "1.3-rev3",
) -> Error | ResourceTagValueModel | None:
    r"""Create Tag Value

     The HTTP POST request to the `/api/v1/resourceTags/values` endpoint creates a tag value. Specify the
    tag definition with the `key` or `resourceTagDefinitionId` property. By default, the tag definition
    must already exist. To create the definition with default settings if the key is new, set the
    `createTagDefinition` parameter to `true`. If the value already exists, the request returns the
    existing value.<div class=\"note\"><strong>NOTE</strong><br>In this version, you can create values
    only for system tags and the predefined Location tag. You can create values of system tags only on a
    backup server managed by Veeam Service Provider Console.</div><p>**Available to**&#58; Backup
    Administrator.</p>

    Args:
        create_tag_definition (bool | Unset):  Default: False.
        x_api_version (str):  Default: '1.3-rev3'.
        body (ResourceTagValueSpec): Tag value settings. Specify the tag definition with the `key`
            or `resourceTagDefinitionId` property.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Error | ResourceTagValueModel
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            create_tag_definition=create_tag_definition,
            x_api_version=x_api_version,
        )
    ).parsed
