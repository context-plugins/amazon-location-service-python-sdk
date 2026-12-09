from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .parsed_query_component import ParsedQueryComponent, ParsedQueryComponentDict
from .parsed_query_secondary_address_component import (
    ParsedQuerySecondaryAddressComponent,
    ParsedQuerySecondaryAddressComponentDict,
)


class GeocodeParsedQueryAddressComponents(SdkBaseModel):
    country: Optional[list[ParsedQueryComponent]] = Field(default=UNSET, alias="Country")
    """The alpha-2 or alpha-3 character code for the country that the results will be present in."""

    region: Optional[list[ParsedQueryComponent]] = Field(default=UNSET, alias="Region")
    """The region or state results should be present in. Example: North Rhine-Westphalia."""

    sub_region: Optional[list[ParsedQueryComponent]] = Field(default=UNSET, alias="SubRegion")
    """The sub-region or county for which results should be present in."""

    locality: Optional[list[ParsedQueryComponent]] = Field(default=UNSET, alias="Locality")
    """The city or locality of the address. Example: Vancouver."""

    district: Optional[list[ParsedQueryComponent]] = Field(default=UNSET, alias="District")
    """The district or division of a city the results should be present in."""

    sub_district: Optional[list[ParsedQueryComponent]] = Field(default=UNSET, alias="SubDistrict")
    """A subdivision of a district. Example: Minden-Lübbecke."""

    postal_code: Optional[list[ParsedQueryComponent]] = Field(default=UNSET, alias="PostalCode")
    """An alphanumeric string included in a postal address to facilitate mail sorting, such as post code, postcode, or
    ZIP code, for which the result should possess."""

    block: Optional[list[ParsedQueryComponent]] = Field(default=UNSET, alias="Block")
    """Name of the block. Example: Sunny Mansion 203 block: 2 Chome"""

    sub_block: Optional[list[ParsedQueryComponent]] = Field(default=UNSET, alias="SubBlock")
    """Name of sub-block. Example: Sunny Mansion 203 sub-block: 4"""

    street: Optional[list[ParsedQueryComponent]] = Field(default=UNSET, alias="Street")
    """The name of the street results should be present in."""

    address_number: Optional[list[ParsedQueryComponent]] = Field(default=UNSET, alias="AddressNumber")
    """The number that identifies an address within a street."""

    building: Optional[list[ParsedQueryComponent]] = Field(default=UNSET, alias="Building")
    """The name of the building at the address."""

    secondary_address_components: Optional[list[ParsedQuerySecondaryAddressComponent]] = Field(
        default=UNSET, alias="SecondaryAddressComponents"
    )
    """Parsed secondary address components from the provided query text. Coverage for
    ParsedQuery.Address.SecondaryAddressComponents is available in the following countries: AUS, AUT, BRA, CAN, ESP,
    FRA, GBR, HKG, IDN, IND, NZL, TUR, TWN, USA"""

    other_components: Optional[list[ParsedQueryComponent]] = Field(default=UNSET, alias="OtherComponents")
    """Additional information extracted from the query that does not correspond to standard address components."""


class GeocodeParsedQueryAddressComponentsDict(TypedDict):
    country: NotRequired[list[ParsedQueryComponentDict]]
    region: NotRequired[list[ParsedQueryComponentDict]]
    sub_region: NotRequired[list[ParsedQueryComponentDict]]
    locality: NotRequired[list[ParsedQueryComponentDict]]
    district: NotRequired[list[ParsedQueryComponentDict]]
    sub_district: NotRequired[list[ParsedQueryComponentDict]]
    postal_code: NotRequired[list[ParsedQueryComponentDict]]
    block: NotRequired[list[ParsedQueryComponentDict]]
    sub_block: NotRequired[list[ParsedQueryComponentDict]]
    street: NotRequired[list[ParsedQueryComponentDict]]
    address_number: NotRequired[list[ParsedQueryComponentDict]]
    building: NotRequired[list[ParsedQueryComponentDict]]
    secondary_address_components: NotRequired[list[ParsedQuerySecondaryAddressComponentDict]]
    other_components: NotRequired[list[ParsedQueryComponentDict]]
