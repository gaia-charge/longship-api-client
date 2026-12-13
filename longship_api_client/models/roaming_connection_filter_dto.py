from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RoamingConnectionFilterDto")


@_attrs_define
class RoamingConnectionFilterDto:
    """
    Attributes:
        roaming_connection_id (str | Unset):
        name (str | Unset):
    """

    roaming_connection_id: str | Unset = UNSET
    name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        roaming_connection_id = self.roaming_connection_id

        name = self.name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if roaming_connection_id is not UNSET:
            field_dict["roamingConnectionId"] = roaming_connection_id
        if name is not UNSET:
            field_dict["name"] = name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        roaming_connection_id = d.pop("roamingConnectionId", UNSET)

        name = d.pop("name", UNSET)

        roaming_connection_filter_dto = cls(
            roaming_connection_id=roaming_connection_id,
            name=name,
        )

        roaming_connection_filter_dto.additional_properties = d
        return roaming_connection_filter_dto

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
