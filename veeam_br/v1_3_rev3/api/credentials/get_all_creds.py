import datetime
from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.credentials_result import CredentialsResult
from ...models.e_authentication_type import EAuthenticationType
from ...models.e_credentials_filters_order_column import ECredentialsFiltersOrderColumn
from ...models.e_credentials_type import ECredentialsType
from ...models.error import Error
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: ECredentialsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    type_filter: list[ECredentialsType] | Unset = UNSET,
    authentication_type_filter: list[EAuthenticationType] | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    include_default_appliance_creds: bool | Unset = UNSET,
    include_hidden_creds: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["x-api-version"] = x_api_version

    params: dict[str, Any] = {}

    params["skip"] = skip

    params["limit"] = limit

    json_order_column: str | Unset = UNSET
    if not isinstance(order_column, Unset):
        json_order_column = order_column.value

    params["orderColumn"] = json_order_column

    params["orderAsc"] = order_asc

    params["nameFilter"] = name_filter

    json_type_filter: list[str] | Unset = UNSET
    if not isinstance(type_filter, Unset):
        json_type_filter = []
        for type_filter_item_data in type_filter:
            type_filter_item = type_filter_item_data.value
            json_type_filter.append(type_filter_item)

    params["typeFilter"] = json_type_filter

    json_authentication_type_filter: list[str] | Unset = UNSET
    if not isinstance(authentication_type_filter, Unset):
        json_authentication_type_filter = []
        for authentication_type_filter_item_data in authentication_type_filter:
            authentication_type_filter_item = authentication_type_filter_item_data.value
            json_authentication_type_filter.append(authentication_type_filter_item)

    params["authenticationTypeFilter"] = json_authentication_type_filter

    json_created_after_filter: str | Unset = UNSET
    if not isinstance(created_after_filter, Unset):
        json_created_after_filter = created_after_filter.isoformat()
    params["createdAfterFilter"] = json_created_after_filter

    json_created_before_filter: str | Unset = UNSET
    if not isinstance(created_before_filter, Unset):
        json_created_before_filter = created_before_filter.isoformat()
    params["createdBeforeFilter"] = json_created_before_filter

    params["includeDefaultApplianceCreds"] = include_default_appliance_creds

    params["includeHiddenCreds"] = include_hidden_creds

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/credentials",
        "params": params,
    }

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> CredentialsResult | Error | None:
    if response.status_code == 200:
        response_200 = CredentialsResult.from_dict(response.json())

        return response_200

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
) -> Response[CredentialsResult | Error]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: ECredentialsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    type_filter: list[ECredentialsType] | Unset = UNSET,
    authentication_type_filter: list[EAuthenticationType] | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    include_default_appliance_creds: bool | Unset = UNSET,
    include_hidden_creds: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> Response[CredentialsResult | Error]:
    """Get All Credentials

     The HTTP GET request to the `/api/v1/credentials` endpoint gets an array of credentials records that
    are added to the backup server.<p>**Available to**&#58; Backup Administrator, Backup Operator,
    Restore Operator, Security Administrator. Also available to custom roles that have backup or restore
    permissions.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (ECredentialsFiltersOrderColumn | Unset): Sorts credentials by one of the
            credentials parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        type_filter (list[ECredentialsType] | Unset):
        authentication_type_filter (list[EAuthenticationType] | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        include_default_appliance_creds (bool | Unset):
        include_hidden_creds (bool | Unset):  Default: True.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CredentialsResult | Error]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
        type_filter=type_filter,
        authentication_type_filter=authentication_type_filter,
        created_after_filter=created_after_filter,
        created_before_filter=created_before_filter,
        include_default_appliance_creds=include_default_appliance_creds,
        include_hidden_creds=include_hidden_creds,
        x_api_version=x_api_version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: ECredentialsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    type_filter: list[ECredentialsType] | Unset = UNSET,
    authentication_type_filter: list[EAuthenticationType] | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    include_default_appliance_creds: bool | Unset = UNSET,
    include_hidden_creds: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> CredentialsResult | Error | None:
    """Get All Credentials

     The HTTP GET request to the `/api/v1/credentials` endpoint gets an array of credentials records that
    are added to the backup server.<p>**Available to**&#58; Backup Administrator, Backup Operator,
    Restore Operator, Security Administrator. Also available to custom roles that have backup or restore
    permissions.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (ECredentialsFiltersOrderColumn | Unset): Sorts credentials by one of the
            credentials parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        type_filter (list[ECredentialsType] | Unset):
        authentication_type_filter (list[EAuthenticationType] | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        include_default_appliance_creds (bool | Unset):
        include_hidden_creds (bool | Unset):  Default: True.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CredentialsResult | Error
    """

    return sync_detailed(
        client=client,
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
        type_filter=type_filter,
        authentication_type_filter=authentication_type_filter,
        created_after_filter=created_after_filter,
        created_before_filter=created_before_filter,
        include_default_appliance_creds=include_default_appliance_creds,
        include_hidden_creds=include_hidden_creds,
        x_api_version=x_api_version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: ECredentialsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    type_filter: list[ECredentialsType] | Unset = UNSET,
    authentication_type_filter: list[EAuthenticationType] | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    include_default_appliance_creds: bool | Unset = UNSET,
    include_hidden_creds: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> Response[CredentialsResult | Error]:
    """Get All Credentials

     The HTTP GET request to the `/api/v1/credentials` endpoint gets an array of credentials records that
    are added to the backup server.<p>**Available to**&#58; Backup Administrator, Backup Operator,
    Restore Operator, Security Administrator. Also available to custom roles that have backup or restore
    permissions.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (ECredentialsFiltersOrderColumn | Unset): Sorts credentials by one of the
            credentials parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        type_filter (list[ECredentialsType] | Unset):
        authentication_type_filter (list[EAuthenticationType] | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        include_default_appliance_creds (bool | Unset):
        include_hidden_creds (bool | Unset):  Default: True.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CredentialsResult | Error]
    """

    kwargs = _get_kwargs(
        skip=skip,
        limit=limit,
        order_column=order_column,
        order_asc=order_asc,
        name_filter=name_filter,
        type_filter=type_filter,
        authentication_type_filter=authentication_type_filter,
        created_after_filter=created_after_filter,
        created_before_filter=created_before_filter,
        include_default_appliance_creds=include_default_appliance_creds,
        include_hidden_creds=include_hidden_creds,
        x_api_version=x_api_version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    skip: int | Unset = UNSET,
    limit: int | Unset = 200,
    order_column: ECredentialsFiltersOrderColumn | Unset = UNSET,
    order_asc: bool | Unset = UNSET,
    name_filter: str | Unset = UNSET,
    type_filter: list[ECredentialsType] | Unset = UNSET,
    authentication_type_filter: list[EAuthenticationType] | Unset = UNSET,
    created_after_filter: datetime.datetime | Unset = UNSET,
    created_before_filter: datetime.datetime | Unset = UNSET,
    include_default_appliance_creds: bool | Unset = UNSET,
    include_hidden_creds: bool | Unset = True,
    x_api_version: str = "1.3-rev3",
) -> CredentialsResult | Error | None:
    """Get All Credentials

     The HTTP GET request to the `/api/v1/credentials` endpoint gets an array of credentials records that
    are added to the backup server.<p>**Available to**&#58; Backup Administrator, Backup Operator,
    Restore Operator, Security Administrator. Also available to custom roles that have backup or restore
    permissions.</p>

    Args:
        skip (int | Unset):
        limit (int | Unset):  Default: 200.
        order_column (ECredentialsFiltersOrderColumn | Unset): Sorts credentials by one of the
            credentials parameters.
        order_asc (bool | Unset):
        name_filter (str | Unset):
        type_filter (list[ECredentialsType] | Unset):
        authentication_type_filter (list[EAuthenticationType] | Unset):
        created_after_filter (datetime.datetime | Unset):
        created_before_filter (datetime.datetime | Unset):
        include_default_appliance_creds (bool | Unset):
        include_hidden_creds (bool | Unset):  Default: True.
        x_api_version (str):  Default: '1.3-rev3'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CredentialsResult | Error
    """

    return (
        await asyncio_detailed(
            client=client,
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            type_filter=type_filter,
            authentication_type_filter=authentication_type_filter,
            created_after_filter=created_after_filter,
            created_before_filter=created_before_filter,
            include_default_appliance_creds=include_default_appliance_creds,
            include_hidden_creds=include_hidden_creds,
            x_api_version=x_api_version,
        )
    ).parsed
