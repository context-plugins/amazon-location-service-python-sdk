from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .secondary_address_component_match_score import (
    SecondaryAddressComponentMatchScore,
    SecondaryAddressComponentMatchScoreDict,
)


class AddressComponentMatchScores(SdkBaseModel):
    country: Optional[float] = Field(default=UNSET, alias="Country")
    """The alpha-2 or alpha-3 character code for the country that the results will be present in."""

    region: Optional[float] = Field(default=UNSET, alias="Region")
    """The region or state results should be to be present in. Example: North Rhine-Westphalia."""

    sub_region: Optional[float] = Field(default=UNSET, alias="SubRegion")
    """The sub-region or county for which results should be present in."""

    locality: Optional[float] = Field(default=UNSET, alias="Locality")
    """The city or locality results should be present in. Example: Vancouver."""

    district: Optional[float] = Field(default=UNSET, alias="District")
    """The district or division of a city the results should be present in."""

    sub_district: Optional[float] = Field(default=UNSET, alias="SubDistrict")
    """A subdivision of a district. Example: Minden-Lübbecke"""

    postal_code: Optional[float] = Field(default=UNSET, alias="PostalCode")
    """An alphanumeric string included in a postal address to facilitate mail sorting, such as post code, postcode, or
    ZIP code, for which the result should possess."""

    block: Optional[float] = Field(default=UNSET, alias="Block")
    """Name of the block. Example: Sunny Mansion 203 block: 2 Chome"""

    sub_block: Optional[float] = Field(default=UNSET, alias="SubBlock")
    """Name of sub-block. Example: Sunny Mansion 203 sub-block: 4"""

    intersection: Optional[list[float]] = Field(default=UNSET, alias="Intersection")
    """Name of the streets in the intersection. Example: ["Friedrichstraße","Unter den Linden"]"""

    address_number: Optional[float] = Field(default=UNSET, alias="AddressNumber")
    """The house number or address results should have."""

    building: Optional[float] = Field(default=UNSET, alias="Building")
    """The name of the building at the address."""

    secondary_address_components: Optional[list[SecondaryAddressComponentMatchScore]] = Field(
        default=UNSET, alias="SecondaryAddressComponents"
    )
    """Match scores for the secondary address components in the result. Coverage for this functionality is available in
    the following countries: AUS, AUT, BRA, CAN, ESP, FRA, GBR, IDN, IND, NZL, TUR, TWN, USA."""


class AddressComponentMatchScoresDict(TypedDict):
    country: NotRequired[float]
    region: NotRequired[float]
    sub_region: NotRequired[float]
    locality: NotRequired[float]
    district: NotRequired[float]
    sub_district: NotRequired[float]
    postal_code: NotRequired[float]
    block: NotRequired[float]
    sub_block: NotRequired[float]
    intersection: NotRequired[list[float]]
    address_number: NotRequired[float]
    building: NotRequired[float]
    secondary_address_components: NotRequired[list[SecondaryAddressComponentMatchScoreDict]]
