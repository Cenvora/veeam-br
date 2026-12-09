from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_authentication_type import EAuthenticationType
from ..models.e_credentials_filters_order_column import ECredentialsFiltersOrderColumn
from ..models.e_credentials_type import ECredentialsType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.resource_tag_query import ResourceTagQuery


T = TypeVar("T", bound="CredentialsFilters")


@_attrs_define
class CredentialsFilters:
    """Filters for credentials records.

    Attributes:
        skip (int | Unset): Number of credentials records to skip.
        limit (int | Unset): Maximum number of credentials records to return.
        order_column (ECredentialsFiltersOrderColumn | Unset): Sorts credentials by one of the credentials parameters.
        order_asc (bool | Unset): If `true`, sorts credentials in ascending order by the `orderColumn` parameter.
        name_filter (str | Unset): Filters credentials by the `nameFilter` pattern. The pattern can match the `username`
            property. To substitute one or more characters, use the asterisk (*) character at the beginning, at the end or
            both.
        include_default_appliance_creds (bool | Unset): If `true`, the response also includes preset credentials records
            of default appliances, such as helper appliances and network extension appliances.
        include_hidden_creds (bool | Unset): If `true`, the response also includes hidden credentials records, which
            Veeam Backup & Replication creates for internal use, for example, temporary credentials. Default: True.
        type_filter (list[ECredentialsType] | Unset): Filters credentials by type. Multiple values may be specified to
            match any of them.
        authentication_type_filter (list[EAuthenticationType] | Unset): Filters Linux credentials by authentication
            type. Credentials that have no authentication type are excluded. Multiple values may be specified to match any
            of them.
        created_after_filter (datetime.datetime | Unset): Returns credentials that are created after the specified date
            and time.
        created_before_filter (datetime.datetime | Unset): Returns credentials that are created before the specified
            date and time.
        resource_tag_query (ResourceTagQuery | Unset): Tag query. An object matches the query only if the object meets
            all conditions of the query. If the `conditions` array is empty, a `resourceTagQuery` filter does not filter
            objects, and the [Get Tag Assignments by Query](Resource-Tags#operation/GetResourceTagAssignments) request
            returns no entities.
    """

    skip: int | Unset = UNSET
    limit: int | Unset = UNSET
    order_column: ECredentialsFiltersOrderColumn | Unset = UNSET
    order_asc: bool | Unset = UNSET
    name_filter: str | Unset = UNSET
    include_default_appliance_creds: bool | Unset = UNSET
    include_hidden_creds: bool | Unset = True
    type_filter: list[ECredentialsType] | Unset = UNSET
    authentication_type_filter: list[EAuthenticationType] | Unset = UNSET
    created_after_filter: datetime.datetime | Unset = UNSET
    created_before_filter: datetime.datetime | Unset = UNSET
    resource_tag_query: ResourceTagQuery | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        skip = self.skip

        limit = self.limit

        order_column: str | Unset = UNSET
        if not isinstance(self.order_column, Unset):
            order_column = self.order_column.value

        order_asc = self.order_asc

        name_filter = self.name_filter

        include_default_appliance_creds = self.include_default_appliance_creds

        include_hidden_creds = self.include_hidden_creds

        type_filter: list[str] | Unset = UNSET
        if not isinstance(self.type_filter, Unset):
            type_filter = []
            for type_filter_item_data in self.type_filter:
                type_filter_item = type_filter_item_data.value
                type_filter.append(type_filter_item)

        authentication_type_filter: list[str] | Unset = UNSET
        if not isinstance(self.authentication_type_filter, Unset):
            authentication_type_filter = []
            for authentication_type_filter_item_data in self.authentication_type_filter:
                authentication_type_filter_item = (
                    authentication_type_filter_item_data.value
                )
                authentication_type_filter.append(authentication_type_filter_item)

        created_after_filter: str | Unset = UNSET
        if not isinstance(self.created_after_filter, Unset):
            created_after_filter = self.created_after_filter.isoformat()

        created_before_filter: str | Unset = UNSET
        if not isinstance(self.created_before_filter, Unset):
            created_before_filter = self.created_before_filter.isoformat()

        resource_tag_query: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resource_tag_query, Unset):
            resource_tag_query = self.resource_tag_query.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if skip is not UNSET:
            field_dict["skip"] = skip
        if limit is not UNSET:
            field_dict["limit"] = limit
        if order_column is not UNSET:
            field_dict["orderColumn"] = order_column
        if order_asc is not UNSET:
            field_dict["orderAsc"] = order_asc
        if name_filter is not UNSET:
            field_dict["nameFilter"] = name_filter
        if include_default_appliance_creds is not UNSET:
            field_dict["includeDefaultApplianceCreds"] = include_default_appliance_creds
        if include_hidden_creds is not UNSET:
            field_dict["includeHiddenCreds"] = include_hidden_creds
        if type_filter is not UNSET:
            field_dict["typeFilter"] = type_filter
        if authentication_type_filter is not UNSET:
            field_dict["authenticationTypeFilter"] = authentication_type_filter
        if created_after_filter is not UNSET:
            field_dict["createdAfterFilter"] = created_after_filter
        if created_before_filter is not UNSET:
            field_dict["createdBeforeFilter"] = created_before_filter
        if resource_tag_query is not UNSET:
            field_dict["resourceTagQuery"] = resource_tag_query

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.resource_tag_query import ResourceTagQuery

        d = dict(src_dict)
        skip = d.pop("skip", UNSET)

        limit = d.pop("limit", UNSET)

        _order_column = d.pop("orderColumn", UNSET)
        order_column: ECredentialsFiltersOrderColumn | Unset
        if isinstance(_order_column, Unset):
            order_column = UNSET
        else:
            order_column = ECredentialsFiltersOrderColumn(_order_column)

        order_asc = d.pop("orderAsc", UNSET)

        name_filter = d.pop("nameFilter", UNSET)

        include_default_appliance_creds = d.pop("includeDefaultApplianceCreds", UNSET)

        include_hidden_creds = d.pop("includeHiddenCreds", UNSET)

        _type_filter = d.pop("typeFilter", UNSET)
        type_filter: list[ECredentialsType] | Unset = UNSET
        if _type_filter is not UNSET:
            type_filter = []
            for type_filter_item_data in _type_filter:
                type_filter_item = ECredentialsType(type_filter_item_data)

                type_filter.append(type_filter_item)

        _authentication_type_filter = d.pop("authenticationTypeFilter", UNSET)
        authentication_type_filter: list[EAuthenticationType] | Unset = UNSET
        if _authentication_type_filter is not UNSET:
            authentication_type_filter = []
            for authentication_type_filter_item_data in _authentication_type_filter:
                authentication_type_filter_item = EAuthenticationType(
                    authentication_type_filter_item_data
                )

                authentication_type_filter.append(authentication_type_filter_item)

        _created_after_filter = d.pop("createdAfterFilter", UNSET)
        created_after_filter: datetime.datetime | Unset
        if isinstance(_created_after_filter, Unset):
            created_after_filter = UNSET
        else:
            created_after_filter = datetime.datetime.fromisoformat(
                _created_after_filter
            )

        _created_before_filter = d.pop("createdBeforeFilter", UNSET)
        created_before_filter: datetime.datetime | Unset
        if isinstance(_created_before_filter, Unset):
            created_before_filter = UNSET
        else:
            created_before_filter = datetime.datetime.fromisoformat(
                _created_before_filter
            )

        _resource_tag_query = d.pop("resourceTagQuery", UNSET)
        resource_tag_query: ResourceTagQuery | Unset
        if isinstance(_resource_tag_query, Unset):
            resource_tag_query = UNSET
        else:
            resource_tag_query = ResourceTagQuery.from_dict(_resource_tag_query)

        credentials_filters = cls(
            skip=skip,
            limit=limit,
            order_column=order_column,
            order_asc=order_asc,
            name_filter=name_filter,
            include_default_appliance_creds=include_default_appliance_creds,
            include_hidden_creds=include_hidden_creds,
            type_filter=type_filter,
            authentication_type_filter=authentication_type_filter,
            created_after_filter=created_after_filter,
            created_before_filter=created_before_filter,
            resource_tag_query=resource_tag_query,
        )

        credentials_filters.additional_properties = d
        return credentials_filters

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
