from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.terminal_reference_dto import TerminalReferenceDto


T = TypeVar("T", bound="ChargepointPatchDto")


@_attrs_define
class ChargepointPatchDto:
    """
    Attributes:
        display_name (str | Unset):
        roaming_name (str | Unset):
        allow_any_token (bool | Unset):
        ou_id (str | Unset):
        ou (str | Unset):
        ou_n_ame (str | Unset):
        tariff_id (str | Unset):
        ad_hoc_tariff_id (str | Unset):
        terminals (list[TerminalReferenceDto] | Unset):
        sim_card_number (str | Unset):
        is_new (bool | Unset):
        max_capacity_in_kw (float | Unset):
        product_id (str | Unset):
        is_quarantined (bool | Unset):
    """

    display_name: str | Unset = UNSET
    roaming_name: str | Unset = UNSET
    allow_any_token: bool | Unset = UNSET
    ou_id: str | Unset = UNSET
    ou: str | Unset = UNSET
    ou_n_ame: str | Unset = UNSET
    tariff_id: str | Unset = UNSET
    ad_hoc_tariff_id: str | Unset = UNSET
    terminals: list[TerminalReferenceDto] | Unset = UNSET
    sim_card_number: str | Unset = UNSET
    is_new: bool | Unset = UNSET
    max_capacity_in_kw: float | Unset = UNSET
    product_id: str | Unset = UNSET
    is_quarantined: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        display_name = self.display_name

        roaming_name = self.roaming_name

        allow_any_token = self.allow_any_token

        ou_id = self.ou_id

        ou = self.ou

        ou_n_ame = self.ou_n_ame

        tariff_id = self.tariff_id

        ad_hoc_tariff_id = self.ad_hoc_tariff_id

        terminals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.terminals, Unset):
            terminals = []
            for terminals_item_data in self.terminals:
                terminals_item = terminals_item_data.to_dict()
                terminals.append(terminals_item)

        sim_card_number = self.sim_card_number

        is_new = self.is_new

        max_capacity_in_kw = self.max_capacity_in_kw

        product_id = self.product_id

        is_quarantined = self.is_quarantined

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if roaming_name is not UNSET:
            field_dict["roamingName"] = roaming_name
        if allow_any_token is not UNSET:
            field_dict["allowAnyToken"] = allow_any_token
        if ou_id is not UNSET:
            field_dict["ouId"] = ou_id
        if ou is not UNSET:
            field_dict["ou"] = ou
        if ou_n_ame is not UNSET:
            field_dict["ouNAme"] = ou_n_ame
        if tariff_id is not UNSET:
            field_dict["tariffId"] = tariff_id
        if ad_hoc_tariff_id is not UNSET:
            field_dict["adHocTariffId"] = ad_hoc_tariff_id
        if terminals is not UNSET:
            field_dict["terminals"] = terminals
        if sim_card_number is not UNSET:
            field_dict["simCardNumber"] = sim_card_number
        if is_new is not UNSET:
            field_dict["isNew"] = is_new
        if max_capacity_in_kw is not UNSET:
            field_dict["maxCapacityInKw"] = max_capacity_in_kw
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if is_quarantined is not UNSET:
            field_dict["isQuarantined"] = is_quarantined

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.terminal_reference_dto import TerminalReferenceDto

        d = dict(src_dict)
        display_name = d.pop("displayName", UNSET)

        roaming_name = d.pop("roamingName", UNSET)

        allow_any_token = d.pop("allowAnyToken", UNSET)

        ou_id = d.pop("ouId", UNSET)

        ou = d.pop("ou", UNSET)

        ou_n_ame = d.pop("ouNAme", UNSET)

        tariff_id = d.pop("tariffId", UNSET)

        ad_hoc_tariff_id = d.pop("adHocTariffId", UNSET)

        terminals = []
        _terminals = d.pop("terminals", UNSET)
        for terminals_item_data in _terminals or []:
            terminals_item = TerminalReferenceDto.from_dict(terminals_item_data)

            terminals.append(terminals_item)

        sim_card_number = d.pop("simCardNumber", UNSET)

        is_new = d.pop("isNew", UNSET)

        max_capacity_in_kw = d.pop("maxCapacityInKw", UNSET)

        product_id = d.pop("productId", UNSET)

        is_quarantined = d.pop("isQuarantined", UNSET)

        chargepoint_patch_dto = cls(
            display_name=display_name,
            roaming_name=roaming_name,
            allow_any_token=allow_any_token,
            ou_id=ou_id,
            ou=ou,
            ou_n_ame=ou_n_ame,
            tariff_id=tariff_id,
            ad_hoc_tariff_id=ad_hoc_tariff_id,
            terminals=terminals,
            sim_card_number=sim_card_number,
            is_new=is_new,
            max_capacity_in_kw=max_capacity_in_kw,
            product_id=product_id,
            is_quarantined=is_quarantined,
        )

        chargepoint_patch_dto.additional_properties = d
        return chargepoint_patch_dto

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
