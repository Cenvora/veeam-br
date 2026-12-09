from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.e_resource_tag_match import EResourceTagMatch
from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceTagCondition")


@_attrs_define
class ResourceTagCondition:
    """Condition of a tag query. The condition matches the tag key exactly and tests the tag value. An object matches the
    query only if the object meets all conditions of the query.

        Attributes:
            key (str): Tag key. Veeam Backup & Replication matches the key exactly but ignores the letter case.
            match (EResourceTagMatch): Match operator for a condition of a tag query. The condition matches the tag key
                exactly, and the operator defines how the tag value is matched.

                | Enum Value | Description |
                |---|---|
                | Equals | The tag value equals the specified value. |
                | StartsWith | The tag value starts with the specified value. |
                | Any | The object has the tag key with any value. Veeam Backup & Replication ignores the specified value. |
            value (str | Unset): Tag value for the `Equals` operator or the beginning of the tag value for the `StartsWith`
                operator. Required if `match` is `Equals` or `StartsWith`. If `match` is `Any`, Veeam Backup & Replication
                ignores the value.
    """

    key: str
    match: EResourceTagMatch
    value: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        match = self.match.value

        value = self.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key": key,
                "match": match,
            }
        )
        if value is not UNSET:
            field_dict["value"] = value

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        key = d.pop("key")

        match = EResourceTagMatch(d.pop("match"))

        value = d.pop("value", UNSET)

        resource_tag_condition = cls(
            key=key,
            match=match,
            value=value,
        )

        resource_tag_condition.additional_properties = d
        return resource_tag_condition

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
