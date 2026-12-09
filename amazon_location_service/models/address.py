from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .country import Country, CountryDict
from .region import Region, RegionDict
from .secondary_address_component import SecondaryAddressComponent, SecondaryAddressComponentDict
from .street_components import StreetComponents, StreetComponentsDict
from .sub_region import SubRegion, SubRegionDict


class Address(SdkBaseModel):
    label: Optional[str] = Field(default=UNSET, alias="Label")
    """Assembled address value built out of the address components, according to the regional postal rules. This is the
    correctly formatted address."""

    country: Optional[Country] = Field(default=UNSET, alias="Country")
    region: Optional[Region] = Field(default=UNSET, alias="Region")
    sub_region: Optional[SubRegion] = Field(default=UNSET, alias="SubRegion")
    locality: Optional[str] = Field(default=UNSET, alias="Locality")
    """The city or locality of the address. Example: Vancouver."""

    district: Optional[str] = Field(default=UNSET, alias="District")
    """The district or division of a locality associated with this address."""

    sub_district: Optional[str] = Field(default=UNSET, alias="SubDistrict")
    """A subdivision of a district. Example: Minden-Lübbecke."""

    postal_code: Optional[str] = Field(default=UNSET, alias="PostalCode")
    """An alphanumeric string included in a postal address to facilitate mail sorting, such as post code, postcode, or
    ZIP code, for which the result should possess."""

    block: Optional[str] = Field(default=UNSET, alias="Block")
    """Name of the block. Not available in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. Example:
    Sunny Mansion 203 block: 2 Chome"""

    sub_block: Optional[str] = Field(default=UNSET, alias="SubBlock")
    """Name of sub-block. Not available in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers. Example:
    Sunny Mansion 203 sub-block: 4"""

    intersection: Optional[list[str]] = Field(default=UNSET, alias="Intersection")
    """Name of the streets in the intersection. Not available in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
    customers. Example: ["Friedrichstraße","Unter den Linden"]"""

    street: Optional[str] = Field(default=UNSET, alias="Street")
    """The name of the street results should be present in."""

    street_components: Optional[list[StreetComponents]] = Field(default=UNSET, alias="StreetComponents")
    """Components of the street. Not available in ap-southeast-1 and ap-southeast-5 regions for GrabMaps customers.
    Example: Yonge from "Yonge street"."""

    address_number: Optional[str] = Field(default=UNSET, alias="AddressNumber")
    """The number that identifies an address within a street."""

    building: Optional[str] = Field(default=UNSET, alias="Building")
    """The name of the building at the address. Not available in ap-southeast-1 and ap-southeast-5 regions for GrabMaps
    customers."""

    secondary_address_components: Optional[list[SecondaryAddressComponent]] = Field(
        default=UNSET, alias="SecondaryAddressComponents"
    )
    """Components that correspond to secondary identifiers on an Address. Secondary address components include
    information such as Suite or Unit Number, Building, or Floor. Not available in ap-southeast-1 and ap-southeast-5
    regions for GrabMaps customers. Coverage for Address.SecondaryAddressComponents is available in the following
    countries: AUS, CAN, NZL, USA, PRI"""


class AddressDict(TypedDict):
    label: NotRequired[str]
    country: NotRequired[CountryDict]
    region: NotRequired[RegionDict]
    sub_region: NotRequired[SubRegionDict]
    locality: NotRequired[str]
    district: NotRequired[str]
    sub_district: NotRequired[str]
    postal_code: NotRequired[str]
    block: NotRequired[str]
    sub_block: NotRequired[str]
    intersection: NotRequired[list[str]]
    street: NotRequired[str]
    street_components: NotRequired[list[StreetComponentsDict]]
    address_number: NotRequired[str]
    building: NotRequired[str]
    secondary_address_components: NotRequired[list[SecondaryAddressComponentDict]]
